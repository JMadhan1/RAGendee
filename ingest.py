import os
import sys
from endee import Endee, Precision
from sentence_transformers import SentenceTransformer
from pypdf import PdfReader
from config import INDEX_NAME, DIMENSION, ENDEE_URL


def recursive_character_split(text: str, chunk_size: int = 500, chunk_overlap: int = 50) -> list[str]:
    """
    Splits text into chunks of approximately `chunk_size` characters,
    with `chunk_overlap` characters of overlap between consecutive chunks.
    Tries to split on paragraph, then sentence, then word boundaries.
    """
    separators = ["\n\n", "\n", ". ", " ", ""]
    chunks = []

    def _split(text: str, sep_idx: int) -> list[str]:
        if len(text) <= chunk_size:
            return [text.strip()] if text.strip() else []

        sep = separators[sep_idx]
        if sep == "":
            # Hard split by character count
            parts = []
            for i in range(0, len(text), chunk_size - chunk_overlap):
                part = text[i:i + chunk_size]
                if part.strip():
                    parts.append(part.strip())
            return parts

        pieces = text.split(sep)
        result = []
        current = ""

        for piece in pieces:
            candidate = (current + sep + piece) if current else piece
            if len(candidate) <= chunk_size:
                current = candidate
            else:
                if current:
                    result.append(current.strip())
                # If a single piece is too large, try the next separator
                if len(piece) > chunk_size and sep_idx + 1 < len(separators):
                    result.extend(_split(piece, sep_idx + 1))
                else:
                    current = piece
        if current and current.strip():
            result.append(current.strip())
        return result

    raw_chunks = _split(text, 0)

    # Apply overlap by including trailing text from previous chunk
    if chunk_overlap > 0 and len(raw_chunks) > 1:
        overlapped = [raw_chunks[0]]
        for i in range(1, len(raw_chunks)):
            prev = raw_chunks[i - 1]
            overlap_text = prev[-chunk_overlap:] if len(prev) >= chunk_overlap else prev
            overlapped.append(overlap_text + " " + raw_chunks[i])
        return overlapped

    return raw_chunks


def load_text_file(file_path: str) -> str:
    """Load text from a .txt file."""
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def load_pdf_file(file_path: str) -> str:
    """Load text from a .pdf file using pypdf."""
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"
    return text


def ingest_document(file_path: str):
    """
    Ingests a document into the Endee vector database.
    Supports .txt and .pdf files.
    """
    if not os.path.exists(file_path):
        print(f"Error: File {file_path} not found.")
        return

    print(f"Loading document: {file_path}")

    # Choose loader based on file extension
    ext = os.path.splitext(file_path)[1].lower()
    try:
        if ext == ".pdf":
            full_text = load_pdf_file(file_path)
        elif ext == ".txt":
            full_text = load_text_file(file_path)
        else:
            print(f"Unsupported file format: {ext}")
            return
    except Exception as e:
        print(f"Error loading document: {e}")
        return

    if not full_text.strip():
        print("Error: Document is empty or could not be parsed.")
        return

    # Split text into chunks
    chunks = recursive_character_split(full_text, chunk_size=500, chunk_overlap=50)
    print(f"Split document into {len(chunks)} chunks.")

    # Initialize Embedding Model
    print("Initializing embedding model (all-MiniLM-L6-v2)...")
    model = SentenceTransformer("all-MiniLM-L6-v2")

    # Connect to Endee
    client = Endee()
    client.set_base_url(ENDEE_URL)

    # Create index if it doesn't exist
    try:
        indices = client.list_indexes()
        idx_list = indices if isinstance(indices, list) else indices.get('indexes', [])
        index_names = [idx['name'] for idx in idx_list]

        if INDEX_NAME not in index_names:
            print(f"Creating index: {INDEX_NAME}")
            client.create_index(
                name=INDEX_NAME,
                dimension=DIMENSION,
                space_type="cosine",
                precision=Precision.INT8
            )
    except Exception as e:
        print(f"Note: Could not verify index existence, attempting to create: {e}")
        try:
            client.create_index(
                name=INDEX_NAME,
                dimension=DIMENSION,
                space_type="cosine",
                precision=Precision.INT8
            )
        except Exception:
            pass  # Index may already exist

    index = client.get_index(INDEX_NAME)

    # Ingest chunks
    filename = os.path.basename(file_path)
    for i, chunk_text in enumerate(chunks):
        embedding = model.encode(chunk_text).tolist()

        metadata = {
            "text": chunk_text,
            "source": filename,
            "chunk_id": i
        }

        try:
            index.upsert([{
                "id": f"{filename}_{i}",
                "vector": embedding,
                "meta": metadata
            }])
            if (i + 1) % 10 == 0 or (i + 1) == len(chunks):
                print(f"Ingested {i + 1}/{len(chunks)} chunks...")
        except Exception as e:
            print(f"Error upserting chunk {i}: {e}")

    print(f"Ingestion complete for {filename}")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        ingest_document(sys.argv[1])
    else:
        print("Usage: python ingest.py <path_to_file>")
