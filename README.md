# Matrix Task Agent

Agente de tareas con estética Matrix. Recibe un objetivo, lo envía a la API gratuita de NVIDIA y devuelve un plan de acción en español.

## Características

- Chat web con respuestas del agente a la izquierda y mensajes del usuario a la derecha.
- Título ASCII animado construido con símbolos.
- Historial con scroll integrado y envío rápido con `Enter`.
- API NVIDIA compatible con OpenAI.

## Requisitos

- Python 3.11 o superior.
- Una API key de [NVIDIA Build](https://build.nvidia.com/).

## Instalación

```powershell
git clone https://github.com/TU_USUARIO/matrix-task-agent.git
cd matrix-task-agent
python -m venv env
.\env\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Editá `.env` y agregá tu clave sin el prefijo `Bearer`:

```env
NVIDIA_API_KEY=nvapi-tu_clave_real
```

## Ejecutar

```powershell
uvicorn main:app --reload
```

Abrí [http://127.0.0.1:8000](http://127.0.0.1:8000) en el navegador.

## Seguridad

El archivo `.env` está ignorado por Git y no se publica. Nunca subas una API key real al repositorio.

## Tecnologías

- FastAPI
- OpenAI Python SDK conectado a NVIDIA Build
- HTML, CSS y JavaScript sin frameworks
