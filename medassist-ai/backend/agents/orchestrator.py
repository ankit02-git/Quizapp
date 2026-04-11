from tools.llm import call_llm
from agents.symptom_agent import SymptomAgent
from agents.doctor_agent import DoctorAgent
from agents.scheme_agent import SchemeAgent
from agents.medicine_agent import MedicineAgent
from agents.first_aid_agent import FirstAidAgent
from agents.emergency_agent import EmergencyAgent
from agents.report_agent import ReportAgent

# Global constant for emergency keywords
EMERGENCY_KEYWORDS = [
    "chest pain",
    "can't breathe",
    "not breathing",
    "unconscious",
    "seizure",
    "accident",
    "bleeding heavily",
    "heart attack",
    "stroke"
]

class Orchestrator:
    def __init__(self):
        # 2. INIT AGENT - Create the instance so it's ready to use
        self.symptom_agent = SymptomAgent()
        self.doctor_agent = DoctorAgent()
        self.scheme_agent = SchemeAgent()
        self.medicine_agent = MedicineAgent()
        self.first_aid_agent = FirstAidAgent()
        self.emergency_agent = EmergencyAgent()
        self.report_agent = ReportAgent()

    # --- MOVED INSIDE THE CLASS ---
    def is_emergency(self, message: str) -> bool:
        msg = message.lower()
        for word in EMERGENCY_KEYWORDS:
            if word in msg:
                return True
        return False
    # ------------------------------

    def classify_intent(self, message: str) -> str:
        prompt = f"""
You are an intent classifier for a healthcare AI system.
Classify the user's message into ONE of these categories:
- symptoms
- find_doctor
- schemes
- medicine
- first_aid
- mental_health
- report
- emergency
- general

Message: "{message}"
Return ONLY the category name.
"""
        # Get the intent from your LLM tool
        intent = call_llm(prompt).strip().lower()

        valid = [
            "symptoms", "find_doctor", "schemes", "medicine",
            "first_aid", "mental_health", "report",
            "emergency", "general"
        ]

        if intent not in valid:
            return "general"

        return intent

    def route(self, message: str) -> str:
        # 🚨 Step 1: Emergency check FIRST
        if self.is_emergency(message):
            print("[DEBUG] Emergency detected")
            return self.emergency_agent.process(message)

        # Step 2: Normal intent classification
        intent = self.classify_intent(message)
        print(f"[DEBUG] Intent detected: {intent}")

        if intent == "symptoms":
            return self.symptom_agent.process(message)

        elif intent == "find_doctor":
            return self.doctor_agent.process(message)

        elif intent == "schemes":
            user_profile = {"income": 200000}
            return self.scheme_agent.process(message, user_profile)

        elif intent == "medicine":
            return self.medicine_agent.process(message)

        elif intent == "first_aid":
            return self.first_aid_agent.process(message)

        elif intent == "mental_health":
            return "🧠 I'm here for you. You are not alone."

        elif intent == "report":
            return self.report_agent.process(message)

        else:
            return call_llm(message)