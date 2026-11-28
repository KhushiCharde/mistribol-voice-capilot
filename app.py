import json
from datetime import datetime

# Built-in site engineering rules (no external API key required)
SITE_RULES = {
    "pipe_slope": {
        "keywords": ["pipe", "slope", "bathroom", "4-inch", "4 inch", "drain"],
        "vernacular_reply": (
            "4-inch bathroom drain pipe ke liye har 1 foot par 1/4 inch (lagbhag 2%) slope rakhein, "
            "aur joint ke liye heavy-duty UPVC/CPVC solvent cement lagayein."
        ),
        "rule_ref": "IS 1742 / Standard Plumbing Slope Guideline",
    },
    "plaster_ratio": {
        "keywords": ["plaster", "cement", "sand", "ratio", "masala"],
        "vernacular_reply": (
            "Andar ki deewar ke plaster ke liye 1:5 (1 bori cement, 5 tasla ret) ka ratio rakhein "
            "aur lagane se pehle deewar ko achhe se geela (curing) kar lein."
        ),
        "rule_ref": "Standard Masonry Plaster Mix 1:5",
    },
    "wiring_safety": {
        "keywords": ["wire", "wiring", "mcb", "current", "electrical", "switch"],
        "vernacular_reply": (
            "Kisi bhi wiring se pehle main MCB band karein. Power socket ke liye 2.5 sq mm aur "
            "lighting ke liye 1.5 sq mm copper wire use karein."
        ),
        "rule_ref": "IS 732 Electrical Wiring Safety",
    },
}


def answer_worker_query(spoken_query: str) -> dict:
    q = spoken_query.lower()
    for topic, data in SITE_RULES.items():
        if any(word in q for word in data["keywords"]):
            return {
                "worker_query": spoken_query,
                "spoken_response": data["vernacular_reply"],
                "reference": data["rule_ref"],
            }
    return {
        "worker_query": spoken_query,
        "spoken_response": "Yeh sawaal site engineer ke review ke liye mark kar diya gaya hai. Kaam shuru karne se pehle plan confirm karein.",
        "reference": "Supervisor Escalation Fallback",
    }


def generate_engineer_report(voice_log: str) -> dict:
    text = voice_log.lower()
    completed = "Second floor plastering completed" if "plaster" in text else "Task update logged"
    shortage = "5 bags cement required" if "cement" in text else "None reported"
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "raw_voice_transcript": voice_log,
        "structured_report": {
            "completed_work": completed,
            "material_requisition": shortage,
            "status": "Action Needed" if shortage != "None reported" else "Logged",
        },
    }


if __name__ == "__main__":
    print("=== MistriBol Voice Co-Pilot Demo ===\n")

    sample_query = "Bathroom ki 4-inch pipe line ke liye kitna slope rakhna hai aur kaunsa adhesive lagega?"
    print("1. Worker Voice Query:")
    print(json.dumps(answer_worker_query(sample_query), indent=2, ensure_ascii=False))

    print("\n2. Voice-to-Engineer Site Report:")
    sample_log = "Doosre floor ka plaster ho gaya, 5 bori cement aur mangwa lo"
    print(json.dumps(generate_engineer_report(sample_log), indent=2, ensure_ascii=False))
