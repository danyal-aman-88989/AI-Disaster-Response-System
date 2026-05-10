import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import gradio as gr
from core.crew_setup import run_disaster_response
from core.config import DEMO_MODE

CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #0a0e1a;
    --surface: #111827;
    --surface2: #1a2235;
    --border: #1e3a5f;
    --accent: #00d4ff;
    --accent2: #ff6b35;
    --accent3: #00ff9d;
    --danger: #ff3d3d;
    --text: #e2e8f0;
    --text-muted: #64748b;
    --card-bg: #0f1923;
}

body, .gradio-container {
    background: var(--bg) !important;
    font-family: 'Space Grotesk', sans-serif !important;
    color: var(--text) !important;
}

.gradio-container {
    max-width: 1400px !important;
    margin: 0 auto !important;
}

/* Header */
.app-header {
    background: linear-gradient(135deg, #0a0e1a 0%, #0d1b2a 50%, #0a1628 100%);
    border-bottom: 1px solid var(--border);
    padding: 28px 40px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}

.app-header::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: radial-gradient(ellipse at 20% 50%, rgba(0,212,255,0.05) 0%, transparent 60%),
                radial-gradient(ellipse at 80% 50%, rgba(255,107,53,0.05) 0%, transparent 60%);
}

.header-title {
    font-size: 26px;
    font-weight: 700;
    color: #ffffff;
    letter-spacing: -0.5px;
    margin: 0;
}

.header-subtitle {
    font-size: 13px;
    color: var(--text-muted);
    margin-top: 4px;
    font-family: 'IBM Plex Mono', monospace;
    letter-spacing: 0.5px;
}

.badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 11px;
    font-weight: 600;
    font-family: 'IBM Plex Mono', monospace;
    letter-spacing: 1px;
    margin-right: 8px;
}

.badge-live { background: rgba(0,255,157,0.15); color: var(--accent3); border: 1px solid rgba(0,255,157,0.3); }
.badge-demo { background: rgba(255,107,53,0.15); color: var(--accent2); border: 1px solid rgba(255,107,53,0.3); }
.badge-ndma { background: rgba(0,212,255,0.1); color: var(--accent); border: 1px solid rgba(0,212,255,0.2); }

/* Panels */
.input-panel, .output-panel {
    background: var(--surface) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 24px !important;
}

.section-label {
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 2px;
    color: var(--text-muted);
    text-transform: uppercase;
    margin-bottom: 16px;
    font-family: 'IBM Plex Mono', monospace;
    padding-bottom: 8px;
    border-bottom: 1px solid var(--border);
}

/* Form inputs */
label {
    font-size: 12px !important;
    font-weight: 600 !important;
    color: var(--text-muted) !important;
    letter-spacing: 0.5px !important;
    text-transform: uppercase !important;
    font-family: 'IBM Plex Mono', monospace !important;
}

input, textarea, select {
    background: var(--card-bg) !important;
    border: 1px solid var(--border) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    transition: border-color 0.2s ease !important;
}

input:focus, textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(0,212,255,0.1) !important;
    outline: none !important;
}

/* Submit button */
.submit-btn {
    background: linear-gradient(135deg, #0077a8 0%, #00a8cc 100%) !important;
    border: none !important;
    border-radius: 10px !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 15px !important;
    letter-spacing: 0.5px !important;
    padding: 14px 28px !important;
    width: 100% !important;
    cursor: pointer !important;
    transition: all 0.2s ease !important;
    font-family: 'Space Grotesk', sans-serif !important;
}

.submit-btn:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 24px rgba(0,212,255,0.3) !important;
}

/* Output cards */
.output-card {
    background: var(--card-bg) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    overflow: hidden !important;
}

.card-header {
    padding: 10px 16px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    font-family: 'IBM Plex Mono', monospace;
    display: flex;
    align-items: center;
    gap: 8px;
}

.card-analysis { border-left: 3px solid #ff3d3d !important; }
.card-analysis .card-header { background: rgba(255,61,61,0.1); color: #ff6b6b; }

.card-resources { border-left: 3px solid #ff9500 !important; }
.card-resources .card-header { background: rgba(255,149,0,0.1); color: #ffaa33; }

.card-routes { border-left: 3px solid #00d4ff !important; }
.card-routes .card-header { background: rgba(0,212,255,0.1); color: var(--accent); }

.card-comms { border-left: 3px solid #00ff9d !important; }
.card-comms .card-header { background: rgba(0,255,157,0.1); color: var(--accent3); }

/* Output textboxes */
.output-text textarea {
    background: transparent !important;
    border: none !important;
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 12px !important;
    line-height: 1.7 !important;
    color: #c9d1e0 !important;
    resize: none !important;
    padding: 16px !important;
}

/* Status bar */
.status-bar {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 10px 16px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 11px;
    color: var(--text-muted);
    margin-bottom: 16px;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* Dropdown */
.gr-dropdown select {
    background: var(--card-bg) !important;
    color: var(--text) !important;
}

/* Agents indicator */
.agents-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    margin-bottom: 16px;
}

.agent-pill {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 11px;
    font-family: 'IBM Plex Mono', monospace;
    color: var(--text-muted);
    text-align: center;
}

.agent-pill.active { border-color: var(--accent); color: var(--accent); background: rgba(0,212,255,0.05); }
"""

HEADER_HTML = f"""
<div class="app-header">
    <div style="display:flex; justify-content:space-between; align-items:center;">
        <div>
            <div style="display:flex; align-items:center; gap:12px; margin-bottom:6px;">
                <span style="font-size:28px;">🇵🇰</span>
                <h1 class="header-title">AI Disaster Response System</h1>
            </div>
            <div class="header-subtitle">Pakistan — NDMA Multi-Agent Intelligence Platform</div>
        </div>
        <div style="text-align:right;">
            <span class="badge badge-ndma">NDMA PROTOCOL</span>
            <span class="badge {'badge-demo' if DEMO_MODE else 'badge-live'}">{'⚡ DEMO MODE' if DEMO_MODE else '🟢 AI LIVE'}</span>
            <div style="margin-top:8px; font-size:11px; color:#4a6280; font-family:'IBM Plex Mono',monospace;">4 AGENTS ACTIVE</div>
        </div>
    </div>
</div>
"""

AGENTS_HTML = """
<div class="agents-grid">
    <div class="agent-pill active">🔍 Analysis</div>
    <div class="agent-pill active">📦 Resources</div>
    <div class="agent-pill active">🗺️ Routes</div>
    <div class="agent-pill active">📢 Comms</div>
</div>
"""

DEMO_NOTE = """
<div class="status-bar">
    ⚡ Running in Demo Mode — add OPENAI_API_KEY to .env for live AI responses | NDMA knowledge base loaded ✓
</div>
""" if DEMO_MODE else """
<div class="status-bar">
    🟢 AI Engine Active — GPT-4o-mini | FAISS RAG loaded | 4 agents ready
</div>
"""


def process_request(disaster_type, city, population, trucks, blocked_roads, hospital_status, severity, progress=gr.Progress()):
    progress(0.1, desc="Initializing agents...")
    try:
        progress(0.25, desc="Agent 1: Analyzing disaster situation...")
        analysis, resources, routes, comms = run_disaster_response(
            disaster_type=disaster_type,
            city=city,
            population=str(int(population)),
            trucks=str(int(trucks)),
            blocked_roads_raw=blocked_roads,
            hospital_status=hospital_status,
            severity=severity,
        )
        progress(0.5, desc="Agent 2: Allocating resources...")
        progress(0.75, desc="Agent 3 & 4: Planning routes and communications...")
        progress(1.0, desc="Complete")
        return analysis, resources, routes, comms
    except Exception as e:
        err = f"[System Error] {str(e)}\n\nPlease check your inputs and try again."
        return err, err, err, err


def build_ui():
    with gr.Blocks(css=CUSTOM_CSS, title="AI Disaster Response — Pakistan") as demo:
        gr.HTML(HEADER_HTML)

        with gr.Row():
            # LEFT: Input Panel
            with gr.Column(scale=1, elem_classes=["input-panel"]):
                gr.HTML('<div class="section-label">📋 Incident Report</div>')
                gr.HTML(AGENTS_HTML)
                gr.HTML(DEMO_NOTE)

                disaster_type = gr.Dropdown(
                    choices=["Flood", "Earthquake", "Landslide", "Cyclone", "Dam Breach", "Industrial Accident", "Drought"],
                    value="Flood",
                    label="Disaster Type",
                )
                city = gr.Dropdown(
                    choices=["Peshawar", "Karachi", "Lahore", "Islamabad", "Quetta", "Multan", "Faisalabad", "Gilgit", "Muzaffarabad", "Sukkur"],
                    value="Peshawar",
                    label="Affected City",
                )
                population = gr.Slider(
                    minimum=500,
                    maximum=500000,
                    value=25000,
                    step=500,
                    label="Population Affected",
                )
                trucks = gr.Slider(
                    minimum=1,
                    maximum=100,
                    value=15,
                    step=1,
                    label="Available Relief Trucks",
                )
                severity = gr.Radio(
                    choices=["Low", "Medium", "High", "Critical"],
                    value="High",
                    label="Severity Level",
                )
                hospital_status = gr.Dropdown(
                    choices=["Fully Operational", "Partially Damaged", "Severely Damaged", "Non-functional"],
                    value="Partially Damaged",
                    label="Hospital Status",
                )
                blocked_roads = gr.Textbox(
                    label="Blocked Roads (comma-separated)",
                    placeholder="e.g. GT Road, Ring Road, N-5",
                    lines=2,
                )

                submit_btn = gr.Button(
                    "🚨 ACTIVATE RESPONSE SYSTEM",
                    elem_classes=["submit-btn"],
                    variant="primary",
                )

                gr.HTML("""
                <div style="margin-top:16px; padding:12px; background:#0a0f1a; border-radius:8px; border:1px solid #1a2a3a;">
                    <div style="font-size:10px; color:#3a5a7a; font-family:'IBM Plex Mono',monospace; line-height:1.8;">
                        ⚙️ SYSTEM STATUS<br>
                        ├─ RAG: FAISS + NDMA Docs ✓<br>
                        ├─ Agents: 4 / 4 Active ✓<br>
                        └─ Mode: {'Demo' if DEMO_MODE else 'Live AI'} ✓
                    </div>
                </div>
                """)

            # RIGHT: Output Panel
            with gr.Column(scale=2, elem_classes=["output-panel"]):
                gr.HTML('<div class="section-label">🛡️ AI Agent Response Dashboard</div>')

                with gr.Row():
                    with gr.Column(elem_classes=["output-card", "card-analysis"]):
                        gr.HTML('<div class="card-header">🔍 Agent 1 — Emergency Analysis</div>')
                        out_analysis = gr.Textbox(
                            label="",
                            lines=10,
                            interactive=False,
                            placeholder="Disaster severity assessment and situation analysis will appear here...",
                            elem_classes=["output-text"],
                        )

                    with gr.Column(elem_classes=["output-card", "card-resources"]):
                        gr.HTML('<div class="card-header">📦 Agent 2 — Resource Allocation</div>')
                        out_resources = gr.Textbox(
                            label="",
                            lines=10,
                            interactive=False,
                            placeholder="Resource allocation plan with truck deployment and supply calculations...",
                            elem_classes=["output-text"],
                        )

                with gr.Row():
                    with gr.Column(elem_classes=["output-card", "card-routes"]):
                        gr.HTML('<div class="card-header">🗺️ Agent 3 — Route Planning</div>')
                        out_routes = gr.Textbox(
                            label="",
                            lines=10,
                            interactive=False,
                            placeholder="Optimized supply routes, convoy plans, and road clearance priorities...",
                            elem_classes=["output-text"],
                        )

                    with gr.Column(elem_classes=["output-card", "card-comms"]):
                        gr.HTML('<div class="card-header">📢 Agent 4 — Communications</div>')
                        out_comms = gr.Textbox(
                            label="",
                            lines=10,
                            interactive=False,
                            placeholder="Emergency broadcasts, SMS alerts, and public safety instructions...",
                            elem_classes=["output-text"],
                        )

                gr.HTML("""
                <div style="margin-top:12px; text-align:center; font-size:10px; color:#1e3a5f; font-family:'IBM Plex Mono',monospace; letter-spacing:1px;">
                    POWERED BY CREWAI MULTI-AGENT FRAMEWORK · NDMA PAKISTAN PROTOCOL · FAISS RAG KNOWLEDGE BASE
                </div>
                """)

        submit_btn.click(
            fn=process_request,
            inputs=[disaster_type, city, population, trucks, blocked_roads, hospital_status, severity],
            outputs=[out_analysis, out_resources, out_routes, out_comms],
            show_progress=True,
        )

    return demo


if __name__ == "__main__":
    app = build_ui()
    app.launch(server_name="0.0.0.0", server_port=7860, share=False, show_error=True)
