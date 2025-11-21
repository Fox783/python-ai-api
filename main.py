from fastapi import FastAPI
from pydantic import BaseModel

from Articulos import router as articulos_router

from sql_generator import generar_sql, es_segura
from db import ejecutar_query

app = FastAPI()

app.include_router(articulos_router)

class Pregunta(BaseModel):
    prompt: str

@app.post("/sql-ai")
def sql_ai(data: Pregunta):

    query = generar_sql(data.prompt)

    if query.startswith("ERROR"):
        return {"error": query}

    if not es_segura(query):
        return {"error": "Query peligrosa bloqueada", "query": query}

    try:
        resultado = ejecutar_query(query)
        resultado = [tuple(r) for r in resultado]

        return {
            "query_generada": query,
            "resultado": resultado
        }

    except Exception as e:
        return {"error": str(e), "query": query}
