from utils.helpers import build_disaster_context


def run_communication(inputs: dict, rag_context: str = "") -> str:
    from core.config import get_llm, DEMO_MODE
    context = build_disaster_context(inputs)

    if DEMO_MODE:
        return _mock_communication(inputs)

    llm = get_llm()
    if llm is None:
        return _mock_communication(inputs)

    prompt = f"""You are the Communication Agent for Pakistan's NDMA disaster response system.

DISASTER SITUATION:
{context}

REFERENCE:
{rag_context or 'Activate Emergency Broadcast System. Issue safety instructions in Urdu and local language.'}

Generate a public communication package including:
1. Emergency broadcast message (2-3 sentences, urgent tone)
2. SMS alert text (max 160 chars)
3. 5 public safety instructions for affected population
4. Guidance for people who need to evacuate
5. Key emergency numbers to broadcast

Write in English. Keep it clear, calm, and actionable. Under 350 words."""

    try:
        response = llm.invoke(prompt)
        return response.content if hasattr(response, "content") else str(response)
    except Exception as e:
        print(f"[CommunicationAgent] LLM error: {e}")
        return _mock_communication(inputs)


def _mock_communication(inputs: dict) -> str:
    city = inputs.get("city", "the affected area")
    dtype = inputs.get("disaster_type", "disaster")
    severity = inputs.get("severity", "High")
    hosp = inputs.get("hospital_status", "Operational")

    hosp_note = ""
    if "partial" in hosp.lower() or "damaged" in hosp.lower():
        hosp_note = "• Go to the NEAREST FUNCTIONAL hospital or field medical camp"
    elif "closed" in hosp.lower() or "non" in hosp.lower():
        hosp_note = "• DO NOT go to local hospitals — report to emergency field medical camps"
    else:
        hosp_note = "• Go to the nearest hospital if you need medical attention"

    return f"""📢 PUBLIC COMMUNICATION PACKAGE — {city.upper()}

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📻 EMERGENCY BROADCAST MESSAGE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
URGENT ALERT: A {severity}-severity {dtype} has struck {city}. All residents must follow official instructions immediately. Government rescue and relief teams are actively deployed. Stay calm and cooperate with authorities.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📱 SMS ALERT (160 chars)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
EMERGENCY: {dtype.upper()} in {city}. Evacuate low-lying areas NOW. Go to nearest relief camp. NDMA Helpline: 1700. Stay away from damaged buildings.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️  PUBLIC SAFETY INSTRUCTIONS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1. 🏃 EVACUATE IMMEDIATELY if you are in a flood zone, near collapsed structures, or instructed by authorities
2. 🚫 DO NOT return home until authorities declare it safe
3. 💧 DRINK ONLY bottled or treated water — do not use tap water
4. 📵 KEEP PHONE CHARGED — use SMS only to preserve network bandwidth
5. 🤝 HELP YOUR NEIGHBORS — assist elderly, disabled, and children to evacuation points

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🚶 EVACUATION GUIDANCE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Move to the nearest designated relief camp or high-ground shelter
• Bring ID documents, medicine, and 3-day food/water supply if possible
• Follow the route marked by rescue personnel and signage
{hosp_note}
• Register your family at the relief camp for tracking

━━━━━━━━━━━━━━━━━━━━━━━━━━━━
📞 EMERGENCY NUMBERS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• NDMA Helpline: 1700 (24/7)
• Emergency Services: 1122 (Punjab) | 115 (KPK) | 021-99261601 (Sindh)
• Pakistan Red Crescent: 042-35761999
• Police Emergency: 15
• Rescue: 1122
• Edhi Foundation: 115"""
