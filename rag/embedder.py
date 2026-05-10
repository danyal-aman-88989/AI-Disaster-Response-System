import os
import pickle
import numpy as np

DOCS_PATH = os.path.join(os.path.dirname(__file__), "docs")
INDEX_PATH = os.path.join(os.path.dirname(__file__), "faiss_index.pkl")


def load_documents() -> list[dict]:
    docs = []
    if not os.path.exists(DOCS_PATH):
        return docs
    for fname in os.listdir(DOCS_PATH):
        fpath = os.path.join(DOCS_PATH, fname)
        if fname.endswith((".txt", ".pdf")):
            try:
                if fname.endswith(".pdf"):
                    from pypdf import PdfReader
                    reader = PdfReader(fpath)
                    text = " ".join(p.extract_text() or "" for p in reader.pages)
                else:
                    with open(fpath, "r", encoding="utf-8") as f:
                        text = f.read()
                # Split into chunks
                chunks = chunk_text(text, chunk_size=400, overlap=50)
                for i, chunk in enumerate(chunks):
                    docs.append({"source": fname, "chunk_id": i, "text": chunk})
            except Exception as e:
                print(f"[Embedder] Error reading {fname}: {e}")
    return docs


def chunk_text(text: str, chunk_size: int = 400, overlap: int = 50) -> list[str]:
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk = " ".join(words[start:end])
        chunks.append(chunk)
        start += chunk_size - overlap
    return chunks


def get_embedder():
    try:
        from sentence_transformers import SentenceTransformer
        return SentenceTransformer("all-MiniLM-L6-v2")
    except Exception as e:
        print(f"[Embedder] SentenceTransformer unavailable: {e}")
        return None


def build_index(force_rebuild: bool = False):
    if os.path.exists(INDEX_PATH) and not force_rebuild:
        return load_index()

    print("[Embedder] Building FAISS index...")
    docs = load_documents()
    if not docs:
        print("[Embedder] No documents found.")
        return None, []

    embedder = get_embedder()
    if embedder is None:
        return None, docs

    try:
        import faiss
        texts = [d["text"] for d in docs]
        embeddings = embedder.encode(texts, show_progress_bar=False)
        embeddings = np.array(embeddings, dtype="float32")
        faiss.normalize_L2(embeddings)
        index = faiss.IndexFlatIP(embeddings.shape[1])
        index.add(embeddings)

        with open(INDEX_PATH, "wb") as f:
            pickle.dump({"index": index, "docs": docs, "embedder_name": "all-MiniLM-L6-v2"}, f)

        print(f"[Embedder] Index built with {len(docs)} chunks.")
        return index, docs
    except Exception as e:
        print(f"[Embedder] FAISS indexing failed: {e}")
        return None, docs


def load_index():
    try:
        with open(INDEX_PATH, "rb") as f:
            data = pickle.load(f)
        print("[Embedder] Index loaded from cache.")
        return data["index"], data["docs"]
    except Exception as e:
        print(f"[Embedder] Could not load index: {e}")
        return None, []
