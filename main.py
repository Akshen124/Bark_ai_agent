import json
from ai_filter import score_lead
from proposal import generate_proposal

# Load leads
with open("leads.json", "r") as f:
    leads = json.load(f)

results = []

for lead in leads:
    print("\n" + "="*50)
    print(f"🔍 Checking: {lead['title']}")

    # 🧠 AI Scoring
    result = score_lead(lead)
    print("📊 AI Score:", result)

    lead_data = {
        "lead": lead,
        "score_result": result
    }

    # 🔥 Filter high-quality leads
    if result["score"] > 0.8:
        print("🔥 High-quality lead detected!")

        # ✍️ Generate Proposal
        proposal = generate_proposal(lead)

        print("\n📩 Generated Proposal:\n")
        print(proposal)

        lead_data["proposal"] = proposal
    else:
        print("❌ Skipped (Low quality lead)")

    results.append(lead_data)

# 💾 Save results
with open("results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\n✅ All leads processed and saved to results.json!")