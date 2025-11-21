from ollama_client import ollama
from schema import SQL_SCHEMA

PROHIBIDAS = ["drop", "delete", "update", "insert", "alter", "truncate"]

def es_segura(query: str) -> bool:
    q = query.lower()
    return not any(p in q for p in PROHIBIDAS)

def generar_sql(instruccion: str) -> str:
    prompt = f"""
Eres un generador estricto de SQL Server.

REGLAS:
- Usa SOLO tablas, columnas y SP del siguiente esquema.
- NO inventes nada.
- Devuelve SOLO SQL sin texto extra.
- Si no puedes resolver la instrucción, responde exactamente:
  ERROR: No existe en el esquema.

Esquema disponible:
{SQL_SCHEMA}

Instrucción:
{instruccion}
"""

    query = ollama(prompt).strip()
    return query
