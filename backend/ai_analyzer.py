import os
import time
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")


def analyze_findings(target, score, findings):

    if not API_KEY:
        return "Gemini API key is not configured."

    if not findings:
        return (
            "No issues were detected by the configured "
            "security checks. This does not guarantee "
            "that the website is completely secure."
        )

    prompt = f"""
Website: {target}
Security Score: {score}/100

Security Findings:
{findings}

In under 100 words:
1. Summarize the security status.
2. Explain the most important issue.
3. Suggest practical improvements.

Use simple English.
Do not invent findings.
"""

    try:
        client = genai.Client(
        api_key=API_KEY,
        http_options={"timeout": 60000}
    )

        response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

        return response.text or "No AI analysis available."

    except Exception as error:
        print("Gemini API error:", error)
        return "AI analysis is temporarily unavailable."

