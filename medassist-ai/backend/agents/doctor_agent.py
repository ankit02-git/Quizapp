from tools.doctor_search import find_doctors
from tools.llm import call_llm


class DoctorAgent:

    def extract_location(self, message: str):
        prompt = f"""
Extract location from this message.

Message: "{message}"

Return only city/village name.
"""
        return call_llm(prompt).strip()

    def process(self, message: str):
        location = self.extract_location(message)

        doctors = find_doctors(location)

        if not doctors:
            return "❌ No doctors found. Please provide a valid location."

        # Format response using LLM
        prompt = f"""
Format these doctor details nicely:

{doctors}

Include:
- Name
- Hospital
- Distance
- Fee
- Availability

Keep it user friendly.
"""

        return call_llm(prompt)