# Premium AI Weather Dashboard

A minimal, production-styled Flask application demonstrating a premium
SaaS-style weather dashboard with an AI-generated health recommendation.

## Tech Stack

- Python 3 / Flask
- Jinja2 templating
- Tailwind CSS (CDN)
- Lucide Icons (CDN)
- Vanilla JavaScript (icon initialization only)

No database. No external APIs. No authentication. Weather data is
hardcoded in `app.py` and passed to the template via Jinja.

## Project Structure

```
weather-ai/
│
├── app.py                 # Flask routes, wiring weather data to the AI service
├── ai_service.py           # Prompt engineering + Claude API call + safe fallback
├── templates/
│   └── index.html          # Single-page dashboard UI
└── README.md
```

## Setup & Run

```bash
pip install flask anthropic python-dotenv
python app.py
```

Then open your browser at:

```
http://127.0.0.1:5000
```

### Enabling live AI recommendations

By default (no API key set) the app uses a deterministic local fallback so
it always runs. To generate the recommendation live via Claude:

1. Create a `.env` file in the project root:
   ```
   ANTHROPIC_API_KEY=your-key-here
   ```
2. Restart the app. `ai_service.py` will detect the key and call the
   Anthropic API on each page load, with the local fallback still active
   as a safety net if the request ever fails.

## Design Highlights

- **Glassmorphism** cards with blurred, translucent backgrounds
- **Gradient background** with soft animated glow accents
- **Responsive 2×2 metric grid** (humidity, wind speed, UV index, condition)
- **Hover + transition effects** on cards for a polished, interactive feel
- **AI Health Recommendation** section styled distinctly with a brain icon,
  generated from the weather data via `generate_ai_recommendation()`

## Notes on "AI" Logic

`generate_ai_recommendation()` in `app.py` composes a natural-language tip
from the weather attributes (temperature, UV index). It's written to mirror
exactly what a prompt-engineered LLM call would return (e.g. "Given this
weather data, write a short, friendly health tip"), while keeping the demo
fully self-contained and dependency-free for a 45-minute interview setting.