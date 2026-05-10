import re
from datetime import datetime


def timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def format_section(title: str, content: str) -> str:
    border = "=" * 50
    return f"{border}\n{title.upper()}\n{border}\n{content}\n"


def safe_int(value, default: int = 0) -> int:
    try:
        return int(value)
    except (ValueError, TypeError):
        return default


def parse_blocked_roads(raw: str) -> list:
    if not raw or not raw.strip():
        return []
    return [r.strip() for r in re.split(r"[,\n;]", raw) if r.strip()]


def build_disaster_context(inputs: dict) -> str:
    return (
        f"Disaster Type: {inputs.get('disaster_type', 'Unknown')}\n"
        f"City: {inputs.get('city', 'Unknown')}\n"
        f"Population Affected: {inputs.get('population', 0):,}\n"
        f"Available Trucks: {inputs.get('trucks', 0)}\n"
        f"Blocked Roads: {', '.join(inputs.get('blocked_roads', [])) or 'None reported'}\n"
        f"Hospital Status: {inputs.get('hospital_status', 'Unknown')}\n"
        f"Severity: {inputs.get('severity', 'High')}"
    )
