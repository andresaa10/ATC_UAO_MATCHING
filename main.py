import os
import uvicorn
from typing import List, Optional
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse
from fastapi.middleware.cors import CORSMiddleware

from servicios import extraer_texto_pdf, calcular_matriz_ajuste
from interfaz import obtener_html_interfaz

app = FastAPI(title="Sistema ATS UAO")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/", response_class=HTMLResponse)
def cargar_vista_principal():
    return obtener_html_interfaz()

@app.post("/procesar-estudiante")
async def procesar_estudiante(
    nombre: str = Form(...),
    carrera: str = Form(...),
    hard_skills: Optional[List[str]] = Form(default=[]),
    soft_skills: Optional[List[str]] = Form(default=[]),
    archivo_cv: Optional[UploadFile] = File(default=None)
):
    texto_cv = ""
    if archivo_cv and archivo_cv.filename.endswith(".pdf"):
        contenido_bytes = await archivo_cv.read()
        texto_cv = extraer_texto_pdf(contenido_bytes)

    hard_totales, soft_totales, resultados = calcular_matriz_ajuste(
        carrera, hard_skills, soft_skills, texto_cv
    )

    return {
        "estudiante": nombre,
        "carrera": carrera,
        "hard_skills": hard_totales,
        "soft_skills": soft_totales,
        "resultados": resultados
    }

if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=puerto)
