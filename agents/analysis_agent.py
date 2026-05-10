from utils.helpers import build_disaster_context


MOCK_ANALYSIS = """
🔴 DISASTER SEVERITY: CRITICAL

SITUATION ASSESSMENT:
The affected area is experiencing a high-impact disaster event requiring immediate multi-agency response. Based on NDMA protocols and current field intelligence, the following assessment has been prepared.

KEY FINDINGS:
• Population at immediate risk requires urgent evacuation and shelter
• Infrastructure damage is significantly impeding response operations
• Medical facilities are operating at reduced capacity, requiring field hospital deployment
• Supply chain disruption demands aerial and alternative ground routing
• Secondary hazards (disease outbreak, structural collapse) must be monitored

IMMEDIATE PRIORITIES (0-6 hours):
1. Life search and rescue operations in collapse zones
2. Medical triage and mass casualty management
3. Evacuation of high-risk populations (elderly, children, disabled)
4. Emergency water and food distribution initiation

SHORT-TERM PRIORITIES (6-48 hours):
1. Temporary shelter establishment for displaced persons
2. Restoration of critical communication networks
3. Road clearance for supply convoys
4. Disease surveillance and prevention protocols

INTER-AGENCY COORDINATION:
Activating Pakistan Army, PRCS, FWO, and UN agencies per National Disaster Response Plan.
"""


def run_analysis(inputs: dict, rag_context: str = "") -> str:
    from core.config import get_llm, DEMO_MODE
    context = build_disaster_context(inputs)

    if DEMO_MODE:
        return _mock_analysis(inputs)

    llm = get_llm()
    if llm is None:
        return _mock_analysis(inputs)

    prompt = f"""You are the Emergency Analysis Agent for Pakistan's National Disaster Management Authority (NDMA).

DISASTER SITUATION:
{context}

REFERENCE KNOWLEDGE:
{rag_context or 'Standard NDMA protocols apply.'}

Provide a concise, structured disaster assessment including:
1. Severity rating (Critical/High/Medium/Low)
2. Immediate situation summary (3-5 sentences)
3. Top 3 immediate priorities (0-6 hours)
4. Top 3 short-term priorities (6-48 hours)
5. Inter-agency coordination needed

Keep response under 300 words. Use bullet points."""

    try:
        response = llm.invoke(prompt)
        return response.content if hasattr(response, "content") else str(response)
    except Exception as e:
        print(f"[AnalysisAgent] LLM error: {e}")
        return _mock_analysis(inputs)


def _mock_analysis(inputs: dict) -> str:
    city = inputs.get("city", "the affected area")
    dtype = inputs.get("disaster_type", "disaster")
    pop = inputs.get("population", 0)
    severity = inputs.get("severity", "High")

    return f"""🔴 SEVERITY: {severity.upper()}

SITUATION ASSESSMENT — {city.upper()}:
A {dtype} event has struck {city}, affecting approximately {pop:,} people. Immediate multi-agency response is required per NDMA protocols.

IMMEDIATE PRIORITIES (0–6 hrs):
• Deploy search & rescue teams to collapse/flood zones
• Activate medical triage centers — field hospitals if needed
• Begin emergency evacuation of vulnerable populations
• Distribute emergency water (15L/person/day per NDMA standard)

SHORT-TERM PRIORITIES (6–48 hrs):
• Establish relief camps on elevated/safe ground
• Restore communication networks and activate EBS
• Clear primary supply routes with FWO support
• Initiate disease surveillance protocols

COORDINATION ACTIVATED:
Pakistan Army | PRCS | FWO | PDMA | UN Agencies"""
