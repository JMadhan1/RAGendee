from endee import Endee
from sentence_transformers import SentenceTransformer
from config import INDEX_NAME, TOP_K, ENDEE_URL

class Retriever:
    def __init__(self):
        print("Initializing retriever...")
        self.model = SentenceTransformer("all-MiniLM-L6-v2")
        self.client = Endee()
        self.client.set_base_url(ENDEE_URL)
        try:
            self.index = self.client.get_index(INDEX_NAME)
        except Exception as e:
            print(f"Error connecting to index {INDEX_NAME}: {e}")
            self.index = None

    def retrieve(self, query: str):
        if self.index is None:
            return []
            
        # Embed the query
        query_vector = self.model.encode(query).tolist()
        
        # Search in Endee
        try:
            results = self.index.query(
                vector=query_vector, 
                top_k=TOP_K
            )
        except Exception as e:
            print(f"Error querying Endee: {e}")
            return []
        
        # Format results
        formatted_results = []
        # Results is expected to be a list of results with 'payload' and 'score'
        for res in results:
            meta = res.get("meta", {}) if isinstance(res, dict) else getattr(res, "meta", {})
            score = res.get("similarity", 0.0) if isinstance(res, dict) else getattr(res, "similarity", 0.0)

            formatted_results.append({
                "text": meta.get("text", "No text found"),
                "score": score,
                "source": meta.get("source", "Unknown")
            })
            
        return formatted_results

def retrieve(query: str):
    retriever = Retriever()
    return retriever.retrieve(query)
