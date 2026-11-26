import re
import google.generativeai as genai
from config import GEMINI_API_KEY

if GEMINI_API_KEY:
    try:
        genai.configure(api_key=GEMINI_API_KEY, transport='rest')
    except Exception as e:
        print(f"GenAI configure error: {e}")

def generate_announcement(route, cause, duration, severity):

    prompt = f"""
You are an official BMTC Public Transport Communication Assistant.

Generate a professional passenger announcement.

Requirements:
- Mention route name.
- Mention delay duration.
- Mention delay cause.
- Apologize for inconvenience.
- Keep the message under 80 words.
- Use simple language suitable for daily commuters.
- DO NOT use markdown formatting, bold text, or asterisks (no ** or *). Output plain spoken text only.

Route: {route}
Cause: {cause}
Delay: {duration}
Severity: {severity}
"""

    if GEMINI_API_KEY:
        for model_name in ["gemini-flash-latest", "gemini-3.8-flash", "gemini-3.5-flash-lite"]:
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content(prompt)
                if response and response.text:
                    # Strip any accidental markdown asterisks
                    cleaned = re.sub(r'[*_#`]', '', response.text).strip()
                    return cleaned
            except Exception as e:
                print(f"Gemini generation error with {model_name}: {e}")

    return f"""
Attention passengers.

BMTC Route {route} is experiencing a {duration}-minute delay due to {cause}.

Severity Level: {severity}

We regret the inconvenience caused.
""".strip()
