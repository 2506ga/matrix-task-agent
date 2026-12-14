import logging
import os
from pathlib import Path
from typing import Literal
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from openai import OpenAI, APIError, APITimeoutError, RateLimitError
from pydantic import BaseModel, Field, field_validator

BASE = Path(__file__).resolve().parent
load_dotenv(BASE / ".env")
logger = logging.getLogger(__name__)
app = FastAPI(title="Matrix Task Agent")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")


class Mensaje(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=8000)


class Consulta(BaseModel):
    mensaje: str = Field(min_length=1, max_length=4000)
    historial: list[Mensaje] = Field(default_factory=list, max_length=10)

    @field_validator("mensaje")
    @classmethod
    def validar_mensaje(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("El mensaje no puede estar vacío")
        return value.strip()


def obtener_cliente():
    key = os.getenv("NVIDIA_API_KEY")
    if not key:
        raise HTTPException(status_code=503, detail="Servicio sin configurar")
    return OpenAI(base_url="https://integrate.api.nvidia.com/v1",
                  api_key=key, timeout=30.0, max_retries=1)


@app.get("/")
def inicio():
    return FileResponse(BASE / "templates" / "index.html")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(consulta: Consulta):
    messages = [
        {"role": "system", "content": "Sos un asistente de planificación de tareas. Respondé en español con pasos concretos. No afirmes haber ejecutado acciones externas."},
        *[m.model_dump() for m in consulta.historial],
        {"role": "user", "content": consulta.mensaje},
    ]
    try:
        with obtener_cliente() as client:
            respuesta = client.chat.completions.create(
                model=os.getenv("NVIDIA_MODEL", "thinkingmachines/inkling-2-mini"),
                messages=messages, temperature=0.5, max_tokens=1000,
            )
        contenido = respuesta.choices[0].message.content if respuesta.choices else None
        if not contenido:
            raise HTTPException(status_code=502, detail="Respuesta vacía del proveedor")
        return {"respuesta": contenido}
    except RateLimitError:
        raise HTTPException(status_code=429, detail="Cuota del proveedor alcanzada")
    except APITimeoutError:
        raise HTTPException(status_code=504, detail="Tiempo de espera agotado")
    except APIError as exc:
        logger.warning("Error del proveedor: %s", type(exc).__name__)
        raise HTTPException(status_code=502, detail="Error del proveedor de IA")
