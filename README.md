# Matrix Task Agent

Asistente de planificación de tareas con estética Matrix, desarrollado con FastAPI y la API compatible con OpenAI de NVIDIA. Genera planes de acción en español y conserva hasta diez mensajes de contexto durante la sesión del navegador.

## Architecture

Browser (HTML/CSS/JS) → FastAPI /chat → NVIDIA API

## Quick start (PowerShell)

```powershell
git clone https://github.com/2506ga/matrix-task-agent.git
cd matrix-task-agent
python -m venv env
.\env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Configure NVIDIA_API_KEY in .env using a key from https://build.nvidia.com/. NVIDIA_MODEL is configurable; verify model availability and quota with your account.

```powershell
uvicorn main:app --reload
```

Open http://127.0.0.1:8000. Health check: /health.

## Security and limitations

- Never commit real credentials.
- Input size and conversational context are bounded.
- Provider errors and timeouts are handled without returning credentials.
- Conversation context is kept in browser memory, not persisted.
- Local prototype: add authentication and server-side rate limiting before exposing it publicly.
- The assistant proposes plans; it does not execute external actions.
- Provider availability, pricing and model support may change.

## Tests

```powershell
python -m pip install pytest httpx
python -m pytest
```

Tests use no real NVIDIA credentials or paid calls.

## Stack

Python 3.11+, FastAPI, Pydantic, OpenAI SDK, NVIDIA API, HTML, CSS and JavaScript.
