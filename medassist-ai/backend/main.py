from fastapi import FastAPI
from pydantic import BaseModel
from agents.orchestrator import Orchestrator
from agents.langgraph_orchestrator import LangGraphOrchestrator
import traceback


# Initialize FastAPI app
app = FastAPI(
    title="MedAssist AI Backend",
    description="Agentic Healthcare System powered by LangGraph & OpenRouter",
    version="1.0.0"
)

# Initialize the Brain (Orchestrator)
orchestrator = LangGraphOrchestrator()

# Define the data structure for incoming requests
class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    """Health check endpoint to verify backend status."""
    return {"message": "MedAssist AI Backend Running 🚀"}

@app.post("/chat")
def chat(request: ChatRequest):
    """
    Main entry point for user messages.
    Routes input through the LangGraph Orchestrator.
    """
    try:
        # The Orchestrator decides which agent (Symptom, Doctor, etc.) handles this
        response = orchestrator.run(request.message)
    except Exception as e:
        tb = traceback.format_exc()
        response = f"Error: {e}\n{tb}"

    return {"response": response}

'''    user_message = request.message

    # The Orchestrator decides which agent (Symptom, Doctor, etc.) handles this
    response = orchestrator.route(user_message)

    return {
        "user_input": user_message,
        "response": response
    }
'''