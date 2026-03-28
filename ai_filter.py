import ollama
import json
import re

def score_lead(lead):
    prompt = f"""
You are an AI that evaluates freelance leads.

Ideal Customer Profile:
- High budget (>2000)
- Web development or app development projects
- Serious business clients

Lead Details:
Title: {lead['title']}
Description: {lead['description']}
Budget: {lead['budget']}
Location: {lead['location']}

Return ONLY valid JSON.
Do not include explanation or text.

Example:
{{"score": 0.9, "reason": "High budget and relevant project"}}
"""

    response = ollama.chat(
        model='llama3',
        messages=[{"role": "user", "content": prompt}]
    )

    text = response['message']['content']

    # 🔥 Better JSON extraction
    try:
        # Find first JSON object
        json_text = text[text.find("{"):text.rfind("}")+1]
        return json.loads(json_text)
    except:
        print("⚠️ Raw AI Output:", text)
        return {"score": 0, "reason": "Parsing error"}