import math
from utils.helpers import build_disaster_context


def run_resource_allocation(inputs: dict, rag_context: str = "") -> str:
    from core.config import get_llm, DEMO_MODE
    context = build_disaster_context(inputs)

    if DEMO_MODE:
        return _mock_resources(inputs)

    llm = get_llm()
    if llm is None:
        return _mock_resources(inputs)

    prompt = f"""You are the Resource Allocation Agent for Pakistan's disaster response system.

DISASTER SITUATION:
{context}

REFERENCE STANDARDS:
{rag_context or 'NDMA standard: 1 truck per 500 persons, 15L water/person/day, 2100 cal/person/day.'}

Create a precise resource allocation plan including:
1. Truck deployment schedule (how many trucks for what)
2. Food & water quantities needed (first 72 hours)
3. Medical resources required
4. Personnel requirements
5. Equipment checklist

Be specific with numbers. Keep under 300 words."""

    try:
        response = llm.invoke(prompt)
        return response.content if hasattr(response, "content") else str(response)
    except Exception as e:
        print(f"[ResourceAgent] LLM error: {e}")
        return _mock_resources(inputs)


def _mock_resources(inputs: dict) -> str:
    pop = inputs.get("population", 1000)
    trucks = inputs.get("trucks", 5)
    city = inputs.get("city", "Affected Area")
    hosp = inputs.get("hospital_status", "Operational")

    trucks_needed = max(1, math.ceil(pop / 500))
    trucks_available = int(trucks)
    trucks_gap = max(0, trucks_needed - trucks_available)

    water_liters = pop * 15
    food_kg = math.ceil(pop * 0.8)
    medical_kits = math.ceil(pop / 100)
    tents = math.ceil(pop / 5)
    rescue_teams = max(2, math.ceil(pop / 2000))

    gap_note = ""
    if trucks_gap > 0:
        gap_note = f"⚠️  SHORTAGE: {trucks_gap} additional trucks needed — request from Army/PDMA"
    else:
        gap_note = f"✅ Sufficient trucks available ({trucks_available} of {trucks_needed} required)"

    hosp_note = ""
    if "partial" in hosp.lower() or "damaged" in hosp.lower():
        hosp_note = "🏥 Field hospital deployment REQUIRED — contact PRCS"
    elif "closed" in hosp.lower() or "non" in hosp.lower():
        hosp_note = "🏥 CRITICAL: All hospitals non-functional — emergency field hospitals × 2"
    else:
        hosp_note = "🏥 Hospitals operational — activate overflow protocols"

    return f"""📦 RESOURCE ALLOCATION PLAN — {city.upper()}

TRUCK DEPLOYMENT (72-hour plan):
• Trucks Available: {trucks_available}
• Trucks Required: {trucks_needed} (1 per 500 people)
• {gap_note}
• Allocation: 40% food/water | 30% medical | 20% shelter | 10% equipment

SUPPLIES REQUIRED (72 hours):
• 💧 Water: {water_liters:,} liters ({pop:,} people × 15L/day × 3 days)
• 🍱 Food Rations: {food_kg:,} kg (2,100 cal/person/day)
• 🏕️  Tents/Shelters: {tents:,} units (1 per 5 persons)
• 🧰 Medical Kits: {medical_kits:,} (1 per 100 persons)

MEDICAL RESOURCES:
• {hosp_note}
• Doctors needed: {max(2, math.ceil(pop/500))}
• Paramedics needed: {max(4, math.ceil(pop/200))}
• Ambulances: {max(2, math.ceil(pop/1000))}
• Blood units: {max(50, math.ceil(pop/50))} (contact PRCS blood bank)

PERSONNEL:
• Rescue Teams: {rescue_teams} × 10-person teams
• Distribution Workers: {max(5, math.ceil(pop/300))}
• Security Personnel: {max(4, math.ceil(pop/500))} (coordinate with Police/Rangers)

PRIORITY CONTACTS:
PDMA Helpline: 1700 | Army Coordination: 111-786-625 | PRCS: 042-35761999"""
