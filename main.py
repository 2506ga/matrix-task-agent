import os
from dotenv import load_dotenv
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

load_dotenv(override=True)

api_key = os.getenv("NVIDIA_API_KEY")

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=api_key,
)

app = FastAPI(title="Agente de tareas")

app.mount("/static", StaticFiles(directory="static"), name="static")

class Consulta(BaseModel):
    mensaje: str


@app.get("/")
def inicio():
    return FileResponse("templates/index.html")


@app.post("/chat")
def chat(consulta: Consulta):
    respuesta = client.chat.completions.create(
        model="thinkingmachines/inkling-2-mini",
        messages=[
            {
                "role": "system",
                "content": "Sos un agente de tareas que responde en español.",
            },
            {"role": "user", "content": consulta.mensaje},
        ],
        temperature=0.5,
        max_tokens=500,
    )
    return {"respuesta": respuesta.choices[0].message.content}
