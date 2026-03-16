# Document Q&A RAG System with Endee Vector Database

This project implements a complete Retrieval-Augmented Generation (RAG) system using **Endee** as the high-performance vector database. It allows users to upload PDF or text documents, index them into a vector space, and perform natural language Q&A using the Groq Llama 3 model.

## 🚀 Features
- **Fast Vector Search**: Powered by Endee (C++ backed vector database).
- **Hybrid Document Support**: Ingest both `.pdf` and `.txt` files.
- **State-of-the-Art LLM**: Uses Groq (Llama 3 8B) for lightning-fast answer generation.
- **Modern UI**: Clean Gradio interface for seamless document management and querying.

## 🏗️ System Architecture
```text
      +----------------+        +----------------------+
      | User Interface | <----> |  Gradio Application  |
      |   (Gradio)     |        |      (app.py)        |
      +----------------+        +----------+-----------+
                                           |
                    +----------------------+-----------------------+
                    |                      |                       |
          +---------v----------+  +--------v---------+    +---------v---------+
          | Document Ingestion |  | Vector Retrieval |    |  Answer Generator |
          |    (ingest.py)     |  |  (retriever.py)  |    |   (generator.py)  |
          +---------+----------+  +--------+---------+    +---------+---------+
                    |                      |                       |
          +---------v----------------------v---------+    +---------v---------+
          |          Endee Vector Database           |    |     Groq API      |
          |           (localhost:8080)               |    |    (Llama 3)      |
          +------------------------------------------+    +-------------------+
```

## 🛠️ Setup Instructions

### 1. Requirements
- Python 3.10+
- Docker & Docker Compose (for Endee server)
- Groq API Key

### 2. Environment Setup
Create a `.env` file in the `rag-endee/` directory:
```env
GROQ_API_KEY=your_groq_api_key_here
```

### 3. Spin up Endee Server
```bash
docker compose up -d
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🏃 How to Run

1. **Start the Application**:
   ```bash
   python app.py
   ```
2. **Ingest Documents**:
   - Go to the **Ingest Documents** tab.
   - Upload a PDF or TXT file and click **Start Ingestion**.
3. **Ask Questions**:
   - Switch to the **Ask Questions** tab.
   - Type your question and click **Get Answer**.

## 🔧 Configuration
You can adjust settings in `config.py`:
- `INDEX_NAME`: Name of the Endee index.
- `TOP_K`: Number of context chunks to retrieve.
- `DIMENSION`: Embedding dimension (384 for `all-MiniLM-L6-v2`).

## 🔍 How Endee is Used
- **Indexing**: Documents are split into chunks, embedded using `sentence-transformers`, and stored in Endee with metadata (source filename and chunk ID).
- **Retrieval**: User queries are embedded and matched against stored vectors using Cosine similarity.
- **Precision**: Uses `INT8` precision for memory efficiency.

## 📄 License
MIT
