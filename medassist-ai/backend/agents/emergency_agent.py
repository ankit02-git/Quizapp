from tools.llm import call_llm


class EmergencyAgent:

    def process(self, message: str):
        prompt = f"""
EMERGENCY SITUATION.

User message:
"{message}"

Give:

🚨 EMERGENCY RESPONSE

1. Immediate steps (clear, short)
2. Call emergency numbers (India):
   - Ambulance: 108
   - Emergency: 112
3. What to do while waiting

Keep it VERY short and urgent.
"""
        return call_llm(prompt)