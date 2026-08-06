import os
from anthropic import Anthropic

# Read the API key from the environment (never hardcode secrets in source).
_client = None
_api_key = os.environ.get("ANTHROPIC_API_KEY")

if _api_key:
    _client = Anthropic(api_key=_api_key)


def _build_prompt(data: dict) -> str:
    """Construct a tightly-scoped prompt from the weather data."""
    return (
        "You are a friendly wellness assistant embedded in a weather app. "
        "Given the following live weather conditions, write ONE short "
        "paragraph (3-4 sentences max) of practical health and lifestyle "
        "advice for someone in that city today. Be warm, natural, and "
        "specific to the numbers below. Do not use headers, bullet points, "
        "or markdown — plain prose only.\n\n"
        f"City: {data['city']}, {data['state']}\n"
        f"Temperature: {data['temperature']}°C\n"
        f"Condition: {data['condition']}\n"
        f"Humidity: {data['humidity']}%\n"
        f"Wind Speed: {data['wind_speed']} km/h\n"
        f"UV Index: {data['uv_index']}"
    )


def _local_fallback(data: dict) -> str:
    """
    Deterministic, dependency-free fallback used when no API key is
    configured or the API call fails. Keeps the app fully functional
    offline / during a live demo.
    """
    tips = []
    if data["uv_index"] == "High":
        tips.append("high UV exposure")
    if data["temperature"] >= 30:
        tips.append("warm temperatures")
    condition_phrase = " and ".join(tips) if tips else "mild conditions"

    return (
        f"Today's weather in {data['city']} is warm with {condition_phrase}. "
        "Stay hydrated throughout the day, wear light cotton clothing, and "
        "apply sunscreen before stepping outside. Outdoor activities are "
        "best planned for the morning or evening, when the sun is less "
        "intense."
    )


def get_ai_recommendation(data: dict) -> str:
    """
    Returns an AI-generated health recommendation for the given weather
    data. Uses Claude if ANTHROPIC_API_KEY is configured; otherwise falls
    back to a local, deterministic recommendation so the app never breaks.
    """
    if not _client:
        return _local_fallback(data)

    try:
        response = _client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=150,
            messages=[{"role": "user", "content": _build_prompt(data)}],
        )
        return response.content[0].text.strip()
    except Exception:
        # Any API/network failure silently degrades to the local version
        # rather than crashing the request.
        return _local_fallback(data)