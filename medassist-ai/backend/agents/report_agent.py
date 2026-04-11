import json
from tools.llm import call_llm


class ReportAgent:

    def extract_values(self, message: str):
        prompt = f"""
Extract medical test values from this.

Return JSON:
[
  {{"test": "...", "value": "...", "normal": "...", "status": "LOW/HIGH/NORMAL"}}
]

Message:
"{message}"

Return ONLY JSON.
"""
        response = call_llm(prompt)

        try:
            return json.loads(response)
        except:
            return []

    def explain_report(self, values):
        prompt = f"""
Explain this medical report in simple language:

{values}

For each:
- Test name
- Your value
- Status
- What it means

Keep it easy (like explaining to a normal person).

End with:
"This is not medical advice. Please consult a doctor."
"""
        return call_llm(prompt)

    def process(self, message: str):
        values = self.extract_values(message)

        if not values:
            return "❌ Could not understand report. Please provide clear values."

        return self.explain_report(values)