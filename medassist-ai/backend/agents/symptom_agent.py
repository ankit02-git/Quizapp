import json
from tools.llm import call_llm


class SymptomAgent:

    def extract_symptoms(self, message: str):
        prompt = f"""
Extract symptoms from this message.

Return JSON list:
[
  {{"symptom": "...", "duration": "...", "severity": "..."}}
]

Message: "{message}"

Return ONLY JSON.
"""

        response = call_llm(prompt)

        try:
            return json.loads(response)
        except:
            return [{
                "symptom": message,
                "duration": "unknown",
                "severity": "unknown"
            }]

    def ask_followups(self, symptoms):
        prompt = f"""
Patient symptoms:
{json.dumps(symptoms)}

Ask 2-3 follow-up questions to better understand condition.

Keep it simple.
"""

        return call_llm(prompt)

    def generate_assessment(self, symptoms):
        prompt = f"""
You are a medical assistant.

Symptoms:
{json.dumps(symptoms)}

Give:

1. Possible conditions (2-3)
2. Urgency (LOW / MODERATE / HIGH / EMERGENCY)
3. What to do now

IMPORTANT:
- Do NOT diagnose
- Use "might", "could"
- Keep simple
"""

        return call_llm(prompt)

    def process(self, message: str):
        symptoms = self.extract_symptoms(message)

        # If not enough info → ask questions
        if len(symptoms) < 2 or any(s["duration"] == "unknown" for s in symptoms):
            return self.ask_followups(symptoms)

        # Else → give assessment
        return self.generate_assessment(symptoms)