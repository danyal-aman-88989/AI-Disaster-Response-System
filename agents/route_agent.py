from utils.helpers import build_disaster_context, parse_blocked_roads


PAKISTAN_ROUTES = {
    "peshawar": {
        "primary": ["N-5 (GT Road)", "M-1 Motorway"],
        "secondary": ["N-45 (Dir Road)", "N-55 (Indus Highway)"],
        "aerial": ["Peshawar Airport (PAF Base)", "Charsadda Helipad"],
    },
    "karachi": {
        "primary": ["M-9 Motorway", "N-25 (RCD Highway)"],
        "secondary": ["N-5 (Super Highway)", "N-10 (Makran Coastal)"],
        "aerial": ["Jinnah International Airport", "PAF Base Masroor"],
    },
    "lahore": {
        "primary": ["M-2 Motorway", "N-5 (GT Road)"],
        "secondary": ["N-55 (Indus Highway)", "N-70 (Multan Road)"],
        "aerial": ["Allama Iqbal International Airport", "Walton Airport"],
    },
    "quetta": {
        "primary": ["N-25 (Quetta-Karachi)", "N-65 (Quetta-Sukkur)"],
        "secondary": ["N-85 (CPEC Route)", "N-70 (Quetta-Multan)"],
        "aerial": ["Quetta International Airport", "Khuzdar Airstrip"],
    },
    "islamabad": {
        "primary": ["M-1 Motorway", "M-2 Motorway"],
        "secondary": ["N-5 (GT Road)", "N-80 (Islamabad-Dera Ismail Khan)"],
        "aerial": ["Islamabad International Airport", "Chaklala Air Base"],
    },
    "default": {
        "primary": ["Main national highway", "Provincial highway"],
        "secondary": ["District road network", "FWO managed routes"],
        "aerial": ["Nearest functional airport/airstrip", "Military helicopter LZ"],
    },
}


def run_route_planning(inputs: dict, rag_context: str = "") -> str:
    from core.config import get_llm, DEMO_MODE
    context = build_disaster_context(inputs)

    if DEMO_MODE:
        return _mock_routes(inputs)

    llm = get_llm()
    if llm is None:
        return _mock_routes(inputs)

    blocked = ", ".join(inputs.get("blocked_roads", [])) or "None reported"
    city = inputs.get("city", "affected area")

    prompt = f"""You are the Route Planning Agent for Pakistan's disaster response system.

DISASTER SITUATION:
{context}

BLOCKED ROADS: {blocked}

REFERENCE DATA:
{rag_context or 'Use NDMA route optimization principles. Identify 2 alternate routes minimum.'}

Provide a route optimization plan for {city} including:
1. Primary supply route (name it specifically)
2. 2 alternative routes if primary is blocked
3. Aerial logistics plan
4. Road clearance priorities (which blocked roads to clear first and why)
5. Estimated travel times

Be specific to Pakistan geography. Under 300 words."""

    try:
        response = llm.invoke(prompt)
        return response.content if hasattr(response, "content") else str(response)
    except Exception as e:
        print(f"[RouteAgent] LLM error: {e}")
        return _mock_routes(inputs)


def _mock_routes(inputs: dict) -> str:
    city = inputs.get("city", "Affected Area").lower()
    blocked = inputs.get("blocked_roads", [])
    trucks = inputs.get("trucks", 5)

    route_data = PAKISTAN_ROUTES.get(city, PAKISTAN_ROUTES["default"])
    primary = route_data["primary"]
    secondary = route_data["secondary"]
    aerial = route_data["aerial"]

    blocked_str = ", ".join(blocked) if blocked else "None reported"

    primary_status = []
    for r in primary:
        is_blocked = any(b.lower() in r.lower() or r.lower() in b.lower() for b in blocked)
        status = "⛔ BLOCKED" if is_blocked else "✅ CLEAR"
        primary_status.append(f"• {r} — {status}")

    secondary_status = []
    for r in secondary:
        is_blocked = any(b.lower() in r.lower() or r.lower() in b.lower() for b in blocked)
        status = "⛔ BLOCKED" if is_blocked else "✅ Available as fallback"
        secondary_status.append(f"• {r} — {status}")

    convoy_size = min(int(trucks), 5)
    return f"""🗺️  ROUTE OPTIMIZATION PLAN — {city.upper()}

BLOCKED ROADS REPORTED: {blocked_str}

PRIMARY SUPPLY ROUTES:
{chr(10).join(primary_status)}

ALTERNATIVE ROUTES:
{chr(10).join(secondary_status)}

AERIAL LOGISTICS:
• Primary LZ: {aerial[0]}
• Secondary LZ: {aerial[1] if len(aerial) > 1 else 'Nearest clear ground'}
• Helicopter sorties: {max(2, convoy_size)} per day
• Drone reconnaissance: Deploy for damage assessment and route scouting

CONVOY PLAN:
• Convoy size: {convoy_size} trucks per run (security manageable)
• Escort: 1 Police/Rangers vehicle per convoy
• Departure: Every 4 hours from staging area
• Night ops: Only with military escort

ROAD CLEARANCE PRIORITIES:
1. Hospital access road (life-critical — clear within 6 hrs)
2. Main supply artery to relief camp (clear within 12 hrs)
3. Secondary access for heavy machinery (clear within 24 hrs)

FWO CONTACT: 051-9272500
Traffic Police Coordination: 1915"""
