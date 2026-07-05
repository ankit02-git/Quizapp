from typing import TypedDict
from langgraph.graph import StateGraph, END

from agents.symptom_agent import SymptomAgent
from agents.doctor_agent import DoctorAgent
from agents.scheme_agent import SchemeAgent
from agents.medicine_agent import MedicineAgent
from agents.first_aid_agent import FirstAidAgent
from agents.emergency_agent import EmergencyAgent
from agents.report_agent import ReportAgent

from tools.llm import call_llm


# =========================
# STATE
# =========================
class State(TypedDict):
    message: str
    response: str
    intent: str


# =========================
# ORCHESTRATOR
# =========================
class LangGraphOrchestrator:

    def __init__(self):
        self.symptom = SymptomAgent()
        self.doctor = DoctorAgent()
        self.scheme = SchemeAgent()
        self.medicine = MedicineAgent()
        self.first_aid = FirstAidAgent()
        self.emergency = EmergencyAgent()
        self.report = ReportAgent()

        self.graph = self.build_graph()

    # =========================
    # INTENT CLASSIFIER
    # =========================
    def classify(self, state: State):
        message = state["message"]

        prompt = f"""
Classify intent:

- symptoms
- find_doctor
- schemes
- medicine
- first_aid
- report
- emergency
- general

Message: "{message}"

Return only one word.
"""
        raw_intent = call_llm(prompt).strip()

        # Accept only one of the valid intents, otherwise fallback to general.
        valid_intents = {
            "symptoms",
            "find_doctor",
            "schemes",
            "medicine",
            "first_aid",
            "emergency",
            "report",
            "general",
        }

        intent = raw_intent.split()[0].lower() if raw_intent else ""
        if intent not in valid_intents:
            intent = "general"

        state["intent"] = intent
        return state

    # =========================
    # ROUTERS
    # =========================
    def route(self, state: State):
        intent = state["intent"]

        if "chest pain" in state["message"].lower():
            return "emergency"

        return intent

    # =========================
    # AGENTS
    # =========================
    def symptom_node(self, state: State):
        state["response"] = self.symptom.process(state["message"])
        return state

    def doctor_node(self, state: State):
        state["response"] = self.doctor.process(state["message"])
        return state

    def scheme_node(self, state: State):
        state["response"] = self.scheme.process(
            state["message"], {"income": 200000}
        )
        return state

    def medicine_node(self, state: State):
        state["response"] = self.medicine.process(state["message"])
        return state

    def first_aid_node(self, state: State):
        state["response"] = self.first_aid.process(state["message"])
        return state

    def emergency_node(self, state: State):
        state["response"] = self.emergency.process(state["message"])
        return state

    def report_node(self, state: State):
        state["response"] = self.report.process(state["message"])
        return state

    def general_node(self, state: State):
        state["response"] = call_llm(state["message"])
        return state

    # =========================
    # BUILD GRAPH
    # =========================
    def build_graph(self):
        workflow = StateGraph(State)

        workflow.add_node("classify", self.classify)

        workflow.add_node("symptoms", self.symptom_node)
        workflow.add_node("find_doctor", self.doctor_node)
        workflow.add_node("schemes", self.scheme_node)
        workflow.add_node("medicine", self.medicine_node)
        workflow.add_node("first_aid", self.first_aid_node)
        workflow.add_node("emergency", self.emergency_node)
        workflow.add_node("report", self.report_node)
        workflow.add_node("general", self.general_node)

        workflow.set_entry_point("classify")

        workflow.add_conditional_edges(
            "classify",
            self.route,
            {
                "symptoms": "symptoms",
                "find_doctor": "find_doctor",
                "schemes": "schemes",
                "medicine": "medicine",
                "first_aid": "first_aid",
                "emergency": "emergency",
                "report": "report",
                "general": "general",
            },
        )

        for node in [
            "symptoms",
            "find_doctor",
            "schemes",
            "medicine",
            "first_aid",
            "emergency",
            "report",
            "general",
        ]:
            workflow.add_edge(node, END)

        return workflow.compile()

    # =========================
    def run(self, message: str):
        state = {
            "message": message,
            "response": "",
            "intent": ""
        }

        result = self.graph.invoke(state)
        return result["response"]