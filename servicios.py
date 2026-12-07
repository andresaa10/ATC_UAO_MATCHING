import io
import pypdf
from typing import List, Tuple
from config import VACANTES_SISTEMA, CATALOGO_HARD_SKILLS

def extraer_texto_pdf(bytes_pdf: bytes) -> str:
    reader = pypdf.PdfReader(io.BytesIO(bytes_pdf))
    texto = ""
    for page in reader.pages:
        texto += page.extract_text() or ""
    return texto

def calcular_matriz_ajuste(
    carrera_estudiante: str,
    hard_ingresadas: List[str],
    soft_ingresadas: List[str],
    texto_pdf: str = ""
) -> Tuple[List[str], List[str], List[dict]]:
    texto_lower = texto_pdf.lower()
    todas_hard = set(hard_ingresadas)

    # Extraer Hard Skills reconocidas en el CV PDF
    for skill in CATALOGO_HARD_SKILLS:
        if skill.lower() in texto_lower:
            todas_hard.add(skill)

    todas_soft = set(soft_ingresadas)
    resultados = []

    # Filtrar vacantes pertenecientes a la carrera del estudiante
    vacantes_filtradas = [v for v in VACANTES_SISTEMA if v["carrera"].lower() == carrera_estudiante.lower()]
    if not vacantes_filtradas:
        vacantes_filtradas = VACANTES_SISTEMA # Fallback por si la carrera no coincide exactamente

    for vacante in vacantes_filtradas:
        req_hard = set(vacante["hard_skills"])
        req_soft = set(vacante["soft_skills"])

        hard_matches = list(todas_hard.intersection(req_hard))
        hard_gaps = list(req_hard - todas_hard)

        soft_matches = list(todas_soft.intersection(req_soft))
        soft_gaps = list(req_soft - todas_soft)

        score_hard = (len(hard_matches) / len(req_hard) * 100) if req_hard else 0
        score_soft = (len(soft_matches) / len(req_soft) * 100) if req_soft else 0

        # Ponderación: 70% Hard Skills + 30% Soft Skills
        score_total = round((score_hard * 0.70) + (score_soft * 0.30))

        resultados.append({
            "titulo": vacante["titulo"],
            "empresa": vacante["empresa"],
            "ubicacion": vacante["ubicacion"],
            "score_total": score_total,
            "score_hard": round(score_hard),
            "score_soft": round(score_soft),
            "hard_matches": hard_matches,
            "hard_gaps": hard_gaps,
            "soft_matches": soft_matches,
            "soft_gaps": soft_gaps,
            "upskilling": vacante["upskilling"]
        })

    resultados.sort(key=lambda x: x["score_total"], reverse=True)
    return list(todas_hard), list(todas_soft), resultados
