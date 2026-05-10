import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
TEMPERATURE = float(os.getenv("TEMPERATURE", "0.3"))

# RAG settings
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
FAISS_INDEX_PATH = os.path.join(os.path.dirname(__file__), "..", "rag", "faiss_index")
DOCS_PATH = os.path.join(os.path.dirname(__file__), "..", "rag", "docs")

# Demo mode: works without API key using mock responses
DEMO_MODE = not bool(OPENAI_API_KEY)

def get_llm():
    """Return LLM instance or None in demo mode."""
    if DEMO_MODE:
        return None
    try:
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(
            model=MODEL_NAME,
            temperature=TEMPERATURE,
            api_key=OPENAI_API_KEY,
        )
    except Exception as e:
        print(f"[Config] LLM init failed: {e}. Running in demo mode.")
        return None
