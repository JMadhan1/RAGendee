import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

INDEX_NAME = "rag_docs"
DIMENSION = 384
TOP_K = 5
ENDEE_URL = "http://127.0.0.1:8080/api/v1"
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Check if API key is present
if not GROQ_API_KEY:
    print("Warning: GROQ_API_KEY not found in environment variables. Please set it in a .env file.")
