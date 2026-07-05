# MedAssist AI

MedAssist is a healthcare assistant prototype with a FastAPI backend and a Streamlit-based UI. It uses OpenRouter for language model responses and routes user requests through an orchestrator to specialized healthcare agents.

## Structure

- `medassist-ai/backend/`: FastAPI backend, orchestration, and AI integration
- `medassist-ai/ui.py`: Streamlit UI for local chat interaction
- `api/main.py`: Vercel Python API entrypoint for backend deployment
- `vercel.json`: Vercel deployment configuration

## Local setup

```bash
cd medassist-ai/backend
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
```

Create `medassist-ai/backend/.env` or copy `.env.example`, then provide:

- `OPENROUTER_API_KEY`
- `MODEL` (default: `openrouter/free`)
- optionally Twilio credentials if used by the app

Run backend:

```bash
cd medassist-ai/backend
.\.venv\Scripts\python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

Run UI:

```bash
cd medassist-ai
python -m streamlit run ui.py --server.port 8501
```

## Vercel deployment

1. Push this repo to GitHub.
2. Connect the repo to Vercel.
3. Set the environment variable `OPENROUTER_API_KEY` in Vercel.
4. Deploy the project from Vercel.

The backend is exposed through `api/main.py` in Vercel.

## Notes

- Do not commit `.env` or secret keys.
- This repository is configured for a backend API deployment; the Streamlit UI is for local development only.
