from fastapi import FastAPI
from pydantic import BaseModel
from data_loader import cargar_sql, dataframe_a_texto
from claude_client import preguntar

app = FastAPI()

# --- Modelo para recibir preguntas ---
class Pregunta(BaseModel):
    consulta_sql: str
    pregunta: str

# --- Endpoint 1: Análisis en lenguaje natural ---
@app.post("/analizar")
def analizar(body: Pregunta):
    df = cargar_sql(body.consulta_sql)
    contexto = dataframe_a_texto(df)
    respuesta = preguntar(body.pregunta, contexto)
    return {"respuesta": respuesta}

# --- Endpoint 2: Datos enriquecidos con resumen ---
@app.get("/resumen")
def resumen(tabla: str):
    df = cargar_sql(f"SELECT * FROM {tabla}")
    contexto = dataframe_a_texto(df)
    resumen = preguntar("Haceme un resumen ejecutivo de estos datos", contexto)
    # Devuelve los datos + el resumen como columna extra
    df["resumen_claude"] = resumen
    return df.to_dict(orient="records")

# --- Endpoint 3: Generar DAX ---
@app.post("/generar_dax")
def generar_dax(body: Pregunta):
    df = cargar_sql(body.consulta_sql)
    contexto = dataframe_a_texto(df)
    dax = preguntar(f"Generame una medida DAX para: {body.pregunta}", contexto)
    return {"dax": dax}