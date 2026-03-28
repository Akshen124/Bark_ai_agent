import ollama

def generate_proposal(lead):
    prompt = f"""
You are a professional freelancer.

Write a 3-paragraph proposal for this client.

Rules:
- Be professional and friendly
- Mention at least 2 details from the request
- Keep it concise

Lead:
Title: {lead['title']}
Description: {lead['description']}
Budget: {lead['budget']}
Location: {lead['location']}
"""

    response = ollama.chat(
        model='llama3',
        messages=[{"role": "user", "content": prompt}]
    )

    return response['message']['content']