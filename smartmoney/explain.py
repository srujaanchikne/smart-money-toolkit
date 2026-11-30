"""Plain-English explanation of results with Gemini (optional), else a template."""
import json, os

PROMPT = ("You explain personal finance to a UK audience in plain English. Using ONLY these results, write "
          "4 short bullet points: what the numbers mean, the cheapest option and why, one practical tip, and a "
          "reminder this is educational, not financial advice. Results: {r}")


def explain(results: dict) -> str:
    key = os.getenv("GEMINI_API_KEY")
    if key:
        try:
            import google.generativeai as genai
            genai.configure(api_key=key)
            return genai.GenerativeModel("gemini-1.5-flash").generate_content(PROMPT.format(r=json.dumps(results, default=str)[:6000])).text
        except Exception as e:
            return f"(AI explainer unavailable: {e})"
    return "Set GEMINI_API_KEY to get an AI explanation. Educational only, not financial advice."
