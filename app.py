"""
Premium AI Weather Dashboard
A minimal, clean Flask application that renders a single hardcoded
weather record along with an AI-generated health recommendation.

Run with:
    pip install flask
    python app.py
"""

from flask import Flask, render_template
from dotenv import load_dotenv

from ai_service import get_ai_recommendation

# Load ANTHROPIC_API_KEY from a local .env file, if present.
load_dotenv()

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Hardcoded weather data (no database / no external weather API calls)
# ---------------------------------------------------------------------------
weather = {
    "city": "Surat",
    "state": "Gujarat",
    "temperature": 31,
    "condition": "Sunny",
    "humidity": 68,
    "wind_speed": 14,
    "uv_index": "High",
}


@app.route("/")
def index():
    """Render the weather dashboard with a live AI health recommendation."""
    ai_recommendation = get_ai_recommendation(weather)
    return render_template(
        "index.html",
        weather=weather,
        ai_recommendation=ai_recommendation,
    )


if __name__ == "__main__":
    app.run(debug=True)