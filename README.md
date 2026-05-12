---
title: Disaster MAS
emoji: 🚨
colorFrom: blue
colorTo: red
sdk: gradio
sdk_version: 4.44.1
python_version: 3.11
app_file: app.py
pinned: false
---
# 🇵🇰  🚨
 Multi-Agent Disaster Response System — Pakistan

> A hackathon-ready multi-agent AI system for coordinated disaster response using NDMA protocols.

---

## 🚀 Quick Start (3 Steps)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. (Optional) Set up API key for live AI
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=your_key_here

# 3. Run
python app.py
```

Open browser → **http://localhost:7860**

---

## 🤖 Agents

| Agent | Role | Output |
|-------|------|--------|
| 🔍 Emergency Analysis | Situation assessment + severity rating | Disaster summary + priorities |
| 📦 Resource Allocation | Trucks, food, water, medical | Deployment plan with numbers |
| 🗺️ Route Planning | Supply routes + convoy plans | Route status + clearance priorities |
| 📢 Communication | Public alerts + safety instructions | Broadcast + SMS + helplines |

---

## ⚡ Demo Mode vs Live Mode

**Demo Mode** (default — no API key needed):
- Structured, realistic mock responses
- Full UI works perfectly
- Great for hackathon demos

**Live Mode** (with OpenAI API key):
- GPT-4o-mini powered responses
- Context-aware using RAG
- Add key to `.env` file

---

## 📁 Project Structure

```
disaster_mas/
├── app.py                  # Main entry point
├── requirements.txt
├── .env.example
├── agents/
│   ├── analysis_agent.py   # Emergency analysis
│   ├── resource_agent.py   # Resource allocation
│   ├── route_agent.py      # Route optimization
│   └── communication_agent.py  # Public comms
├── core/
│   ├── config.py           # LLM + env config
│   └── crew_setup.py       # Agent orchestrator
├── rag/
│   ├── embedder.py         # FAISS index builder
│   ├── retriever.py        # Semantic search
│   └── docs/               # NDMA knowledge base
├── ui/
│   └── gradio_app.py       # Gradio dashboard UI
└── utils/
    └── helpers.py          # Shared utilities
```

---

## 🛠️ Troubleshooting

**`ModuleNotFoundError`** → Run `pip install -r requirements.txt`

**Sentence transformer slow download** → First run downloads ~80MB model. Wait for it.

**FAISS not available** → Falls back to keyword search automatically.

**Port 7860 in use** → Edit `app.py`: change `server_port=7861`

**OpenAI error** → Check API key in `.env`. System falls back to demo mode automatically.

---

## 🌐 Deployment

### Local
```bash
python app.py
```

### Google Cloud Run
```bash
gcloud run deploy disaster-mas \
  --source . \
  --platform managed \
  --region asia-south1 \
  --allow-unauthenticated \
  --set-env-vars OPENAI_API_KEY=your_key
```

### Share public URL (Gradio)
Change `share=False` → `share=True` in `app.py`

---

## 📋 Input Fields

| Field | Description | Example |
|-------|-------------|---------|
| Disaster Type | Type of emergency | Flood, Earthquake |
| Affected City | Pakistani city | Peshawar, Karachi |
| Population Affected | Number of people | 25,000 |
| Available Trucks | Relief vehicles | 15 |
| Severity | Emergency level | High, Critical |
| Hospital Status | Medical facility state | Partially Damaged |
| Blocked Roads | Comma-separated roads | GT Road, Ring Road |

---

*Built for Pakistan NDMA Hackathon — Multi-Agent AI Disaster Response*
