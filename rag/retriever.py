import numpy as np
from rag.embedder import build_index, get_embedder

_index = None
_docs = []
_embedder = None


def init_rag():
    global _index, _docs, _embedder
    _index, _docs = build_index()
    _embedder = get_embedder()
    return _index is not None


def retrieve(query: str, top_k: int = 3) -> str:
    global _index, _docs, _embedder

    if _index is None or _embedder is None or not _docs:
        return _fallback_retrieve(query)

    try:
        import faiss
        q_emb = _embedder.encode([query], show_progress_bar=False)
        q_emb = np.array(q_emb, dtype="float32")
        faiss.normalize_L2(q_emb)
        scores, indices = _index.search(q_emb, min(top_k, len(_docs)))
        results = []
        for idx in indices[0]:
            if 0 <= idx < len(_docs):
                results.append(_docs[idx]["text"])
        return "\n\n".join(results) if results else _fallback_retrieve(query)
    except Exception as e:
        print(f"[Retriever] Search error: {e}")
        return _fallback_retrieve(query)


def _fallback_retrieve(query: str) -> str:
    """Keyword-based fallback when FAISS is unavailable."""
    keywords = query.lower().split()
    scored = []
    for doc in _docs:
        text_lower = doc["text"].lower()
        score = sum(1 for kw in keywords if kw in text_lower)
        if score > 0:
            scored.append((score, doc["text"]))
    scored.sort(reverse=True)
    top = [t for _, t in scored[:3]]
    if top:
        return "\n\n".join(top)
    # Last resort: return first doc chunk
    return _docs[0]["text"] if _docs else "No reference data available."
