import pandas as pd
import os

PROGRAMAS_INGENIERIA_UAO = [
    "Ingeniería Ambiental",
    "Ingeniería Biomédica",
    "Ingeniería Industrial",
    "Ingeniería Informática",
    "Ingeniería Mecatrónica",
    "Ingeniería Mecánica",
    "Ingeniería Multimedia",
    "Ingeniería de Sistemas",
    "Ingeniería Electrónica y Telecomunicaciones",
    "Ingeniería de Datos e Inteligencia Artificial"
]

CATALOGO_SOFT_SKILLS = [
    "Pensamiento analítico",
    "Pensamiento creativo",
    "Resiliencia, flexibilidad y agilidad",
    "Liderazgo e influencia social",
    "Motivación y autoconocimiento",
    "Empatía y escucha activa",
    "Curiosidad y aprendizaje continuo",
    "Orientación al servicio y atención al cliente",
    "Gestión del talento",
    "Pensamiento sistémico",
    "Resolución de problemas complejos",
    "Trabajo en equipo",
    "Comunicación asertiva",
    "Autogestión"
]

VACANTES_SISTEMA = []
HARD_SKILLS_POR_CATEGORIA = {}
CATALOGO_HARD_SKILLS = []

def obtener_categoria_tematica(skill: str) -> str:
    s = skill.lower()
    if any(k in s for k in ['python', 'c++', 'java', 'javascript', 'typescript', 'c#', 'react', 'next.js', 'fastapi', 'spring boot', 'html5', 'css3', 'tailwind', 'cypress', 'selenium', 'flutter']):
        return "Programación & Desarrollo Software"
    elif any(k in s for k in ['sql', 'bigquery', 'nosql', 'spark', 'pyspark', 'airflow', 'snowflake', 'redshift', 'pinecone', 'chroma', 'vector databases', 'modelado de datos']):
        return "Bases de Datos & Big Data"
    elif any(k in s for k in ['pytorch', 'tensorflow', 'llms', 'prompt engineering', 'mlops', 'computer vision', 'opencv', 'transformers', 'huggingface', 'nlp', 'genai']):
        return "Inteligencia Artificial & Ciencia de Datos"
    elif any(k in s for k in ['docker', 'kubernetes', 'aws', 'azure', 'linux', 'ci/cd', 'git', 'github', 'ethical hacking', 'siem', 'firewalls', 'seguridad', 'sysadmin', 'sre']):
        return "Nube, DevOps & Ciberseguridad"
    elif any(k in s for k in ['cisco', 'ccna', 'ccnp', '4g/5g', 'fibra óptica', 'gpon', 'ftth', 'otdr', 'tcp/ip', 'mpls', 'rf', 'radiofrecuencia']):
        return "Redes & Telecomunicaciones"
    elif any(k in s for k in ['plc', 'scada', 'ros2', 'bot', 'fanuc', 'kuka', 'modbus', 'profinet', 'can', 'neumática', 'electroneumática', 'automatización', 'cobots', 'drives']):
        return "Robótica, PLC & Automatización Industrial"
    elif any(k in s for k in ['iot', 'sistemas embebidos', 'microcontroladores', 'altium', 'pcb', 'firmware', 'hardware', 'smart grid']):
        return "Sistemas Embebidos, IoT & Hardware"
    elif any(k in s for k in ['solidworks', 'ansys', 'fea', 'cad', 'vibraciones', 'fallas mecánicas', 'hidráulicos', 'termodinámica', 'plantas solares', 'materiales']):
        return "Diseño Mecánico, CAE & Energía"
    elif any(k in s for k in ['figma', 'adobe xd', 'ux/ui', 'blender', 'maya', '3d', 'unity', 'unreal', 'arcore', 'realidad aumentada', 'after effects', 'premiere', 'audio']):
        return "Diseño UX/UI, 3D, Videojuegos & VFX"
    elif any(k in s for k in ['lean', 'kaizen', '5s', 'spc', 'mrp', 'power bi', 'tableau', 'excel', 'sap', 'inventarios', 'logística', 'procesos', 'iso 9001']):
        return "Gestión de Procesos, Analytics & Operaciones"
    elif any(k in s for k in ['invima', '4725', 'metrología', 'tecnovigilancia', 'dispositivos médicos', 'imagenología', 'biomecánica']):
        return "Ingeniería Biomédica & Tecnología Médica"
    elif any(k in s for k in ['pma', 'ptar', 'matriz legal', 'cvc', 'anla', 'siso', 'respel', 'gis', 'qgis', 'huella de carbono', 'impacto ambiental', 'hídricos']):
        return "Gestión Ambiental, Sostenibilidad & HSEQ"
    else:
        return "Otras Competencias Técnicas"

try:
    ruta_csv = "vacantes_uao.csv" if os.path.exists("vacantes_uao.csv") else "/content/vacantes_uao.csv"
    ruta_xlsx = "vacantes_uao.xlsx" if os.path.exists("vacantes_uao.xlsx") else "/content/vacantes_uao.xlsx"

    if os.path.exists(ruta_csv):
        df_vacantes = pd.read_csv(ruta_csv)
    elif os.path.exists(ruta_xlsx):
        df_vacantes = pd.read_excel(ruta_xlsx)
    else:
        raise FileNotFoundError("No se encontró 'vacantes_uao.csv' ni 'vacantes_uao.xlsx'.")

    vacantes_temp = []

    for _, row in df_vacantes.iterrows():
        carrera = str(row['carrera']).strip()
        h_skills = [s.strip() for s in str(row['hard_skills']).split(';') if s.strip()]
        s_skills = [s.strip() for s in str(row['soft_skills']).split(';') if s.strip()]

        # Categorización por temática
        for skill in h_skills:
            categoria_tematica = obtener_categoria_tematica(skill)
            if categoria_tematica not in HARD_SKILLS_POR_CATEGORIA:
                HARD_SKILLS_POR_CATEGORIA[categoria_tematica] = set()
            HARD_SKILLS_POR_CATEGORIA[categoria_tematica].add(skill)

        vacantes_temp.append({
            "carrera": carrera,
            "titulo": str(row['titulo']).strip(),
            "empresa": str(row['empresa']).strip(),
            "ubicacion": str(row['ubicacion']).strip(),
            "hard_skills": h_skills,
            "soft_skills": s_skills,
            "upskilling": str(row['upskilling']).strip()
        })

    VACANTES_SISTEMA = vacantes_temp

    all_skills = set()
    for cat in HARD_SKILLS_POR_CATEGORIA:
        HARD_SKILLS_POR_CATEGORIA[cat] = sorted(list(HARD_SKILLS_POR_CATEGORIA[cat]))
        all_skills.update(HARD_SKILLS_POR_CATEGORIA[cat])

    CATALOGO_HARD_SKILLS = sorted(list(all_skills))
    print(f"✅ Vacantes e Ingesta Temática Exitosa ({len(VACANTES_SISTEMA)} vacantes / {len(HARD_SKILLS_POR_CATEGORIA)} categorías temáticas).")

except Exception as e:
    print("❌ Error al cargar vacantes en config.py:", e)
