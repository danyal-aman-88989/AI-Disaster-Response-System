"""
AI Multi-Agent Disaster Response System — Pakistan
Entry point: python app.py
"""
import sys
import os

# Ensure project root is in path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.gradio_app import build_ui

if __name__ == "__main__":
    print("=" * 60)
    print("  🇵🇰  AI DISASTER RESPONSE SYSTEM — PAKISTAN")
    print("  Multi-Agent NDMA Response Platform")
    print("=" * 60)

    from core.config import DEMO_MODE
    if DEMO_MODE:
        print("\n  ⚡ Mode: DEMO (no API key) — structured mock responses")
        print("  → Add OPENAI_API_KEY to .env for live AI responses\n")
    else:
        print("\n  🟢 Mode: LIVE — AI-powered responses enabled\n")

    print("  Initializing RAG knowledge base...")
    from rag.retriever import init_rag
    rag_ok = init_rag()
    print(f"  RAG Status: {'✓ FAISS index ready' if rag_ok else '⚠ Fallback mode (keyword search)'}")

    print("\n  Launching Gradio UI at http://localhost:7860")
    print("=" * 60)

    app = build_ui()
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True,
        quiet=False,
    )
