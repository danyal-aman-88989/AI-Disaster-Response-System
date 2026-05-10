import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.helpers import parse_blocked_roads, safe_int
from rag.retriever import retrieve, init_rag
from agents.analysis_agent import run_analysis
from agents.resource_agent import run_resource_allocation
from agents.route_agent import run_route_planning
from agents.communication_agent import run_communication

_rag_initialized = False


def ensure_rag():
    global _rag_initialized
    if not _rag_initialized:
        _rag_initialized = init_rag()


def run_disaster_response(
    disaster_type: str,
    city: str,
    population: str,
    trucks: str,
    blocked_roads_raw: str,
    hospital_status: str,
    severity: str = "High",
) -> tuple[str, str, str, str]:
    """
    Orchestrate all 4 agents and return their outputs.
    Returns: (analysis, resources, routes, communication)
    """
    ensure_rag()

    inputs = {
        "disaster_type": disaster_type.strip() or "Flood",
        "city": city.strip() or "Peshawar",
        "population": safe_int(population, 5000),
        "trucks": safe_int(trucks, 10),
        "blocked_roads": parse_blocked_roads(blocked_roads_raw),
        "hospital_status": hospital_status.strip() or "Operational",
        "severity": severity,
    }

    # Fetch relevant RAG context
    query = f"{inputs['disaster_type']} disaster response {inputs['city']} Pakistan"
    try:
        rag_ctx = retrieve(query, top_k=3)
    except Exception:
        rag_ctx = ""

    # Run agents sequentially (safe, no threading issues)
    try:
        analysis = run_analysis(inputs, rag_ctx)
    except Exception as e:
        analysis = f"[Analysis Agent Error] {e}"

    try:
        resources = run_resource_allocation(inputs, rag_ctx)
    except Exception as e:
        resources = f"[Resource Agent Error] {e}"

    try:
        routes = run_route_planning(inputs, rag_ctx)
    except Exception as e:
        routes = f"[Route Agent Error] {e}"

    try:
        communication = run_communication(inputs, rag_ctx)
    except Exception as e:
        communication = f"[Communication Agent Error] {e}"

    return analysis, resources, routes, communication
