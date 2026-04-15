from groq import Groq
import os
import json
import re
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def get_smart_summary(article_text: str):
    short_text = article_text[:8000]
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system", 
                    "content": "You are a Lead Structural Analyst. You deconstruct news into power dynamics, leverage shifts, and systemic risks. Avoid metaphors. Use high-level logic."
                },
                {
                    "role": "user", 
                    "content": f"""
                    Deconstruct this article into a high-fidelity intelligence map.
                    
                    SCHEMA:
                    {{
                      "executive_brief": "3-sentence strategic summary.",
                      "power_dynamics": [
                        {{
                          "actor": "Entity",
                          "leverage_score": 1-10,
                          "current_move": "The specific tactical action",
                          "strategic_rationale": "The underlying 'why' (e.g. 'Hedging against inflation', 'Consolidating market share')",
                          "unseen_risk": "What could blow this move up?"
                        }}
                      ],
                      "systemic_impact": [
                        {{"sector": "Economic/Politics/Tech", "ripple_effect": "The secondary consequence", "severity": "High/Med/Low"}}
                      ],
                      "deep_data": [
                        {{"label": "Metric", "value": 0, "unit": "unit", "benchmark": "Contextual average"}}
                      ],
                      "radar": {{"geopolitical": 0, "economic": 0, "tech": 0, "social": 0, "urgency": 0}},
                      "raw_intel": "250-word deep-dive on the structural forces and historical parallels.",
                      "prediction_horizon": {{
                        "stage_1_trigger": "The specific event that starts the next phase",
                        "stage_2_outcome": "The mid-term structural shift",
                        "terminal_state": "The final 12-month landscape"
                      }}
                    }}

                    Article: {short_text}
                    """
                }
            ]
        )

        # CLEANUP LOGIC: Strip any markdown backticks if the AI adds them
        raw_content = response.choices[0].message.content
        json_str = re.search(r'\{.*\}', raw_content, re.DOTALL)
        if json_str:
            return json.loads(json_str.group())
        return json.loads(raw_content)

    except Exception as e:
        print(f"🧠 Brain Error: {e}")
        return {
            "executive_brief": "Intelligence engine encountered a formatting hiccup.",
            "the_system": [],
            "deep_data": [],
            "entities": [],
            "radar": {"geopolitical": 50, "economic": 50, "tech_innovation": 50, "social_impact": 50, "urgency": 50},
            "the_raw_truth": f"Technical Log: {str(e)}",
            "prediction": {"short_term": "Pending", "medium_term": "Pending", "long_term": "Pending"}
        }

def get_deep_explanation(term: str, article_context: str):
    """The Rabbit Hole Engine"""
    try:
        prompt = f"Deep-dive into '{term}' based on: {article_context}. Return JSON: {{'name', 'context', 'analogy', 'visual_query'}}"
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}]
        )
        raw_content = completion.choices[0].message.content
        json_str = re.search(r'\{.*\}', raw_content, re.DOTALL)
        return json.loads(json_str.group() if json_str else raw_content)
    except:
        return {"name": term, "context": "Deep dive unavailable.", "analogy": "Link broken."}