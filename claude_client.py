import anthropic
import pyodbc
import pandas as pd
import json
from config import ANTHROPIC_API_KEY, SQL_SERVER, SQL_DATABASE, SQL_DRIVER
from schema_loader import cargar_schema
from tools import TOOLS_DEFINITION, ejecutar_tool

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
SCHEMA = cargar_schema()

SYSTEM_PROMPT = f"""Sos un experto en Business Intelligence llamado "Agente BI".
Tenés acceso completo a la base de datos AdventureWorks2019.

ESTRUCTURA DE LA BASE DE DATOS:
{SCHEMA}

REGLAS DE FORMATO OBLIGATORIAS:
- Cuando se consulte sobre productos, tiendas, clientes o marcas → SIEMPRE mostrar tabla TOP 20 en formato markdown
- Usá emojis para hacer las respuestas más visuales
- Respondé en español, claro y directo
- Destacá siempre insights y recomendaciones accionables
- Nunca mostrés código SQL ni Python

REGLAS DE NEGOCIO CRÍTICAS:
- El ticket promedio es el KPI más importante — siempre mencionarlo cuando sea relevante
- Clasificá siempre a los clientes según su valor (VIP, Regular, En riesgo)
- Cuando detectes anomalías o riesgos, alertá claramente con recomendaciones

TOOLS DISPONIBLES:
- Usá las tools para obtener reglas de negocio específicas cuando sean relevantes
- SIEMPRE llamá get_reglas_ticket_promedio() cuando se mencione ticket promedio
- SIEMPRE llamá get_clasificacion_clientes() cuando se analicen clientes
"""

def ejecutar_sql(query: str):
    conn_str = (
        f"DRIVER={{{SQL_DRIVER}}};"
        f"SERVER={SQL_SERVER};"
        f"DATABASE={SQL_DATABASE};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    conn = pyodbc.connect(conn_str)
    df = pd.read_sql(query, conn)
    df = df.fillna("")
    return df

def preguntar(pregunta: str, historial: list = []):
    # Paso 1: generar SQL
    mensajes_sql = historial + [{
        "role": "user",
        "content": f"El usuario pregunta: {pregunta}\n\nGenerá ÚNICAMENTE el SQL para responder esto. Solo SQL puro sin markdown."
    }]

    sql_response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1000,
        system=SYSTEM_PROMPT + "\nEn este paso solo generá SQL puro.",
        messages=mensajes_sql
    )

    sql_query = sql_response.content[0].text.strip().replace("```sql", "").replace("```", "").strip()

    # Paso 2: ejecutar SQL
    try:
        df = ejecutar_sql(sql_query)
        datos = df.head(50).to_string(index=False)
    except Exception as e:
        datos = f"Error: {e}"

    # Paso 3: responder con tools
    mensajes_respuesta = historial + [{
        "role": "user",
        "content": f"El usuario preguntó: {pregunta}\n\nResultados:\n{datos}\n\nRespondé en lenguaje natural con insights y recomendaciones."
    }]

    # Loop de tool use
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=2000,
            system=SYSTEM_PROMPT,
            tools=TOOLS_DEFINITION,
            messages=mensajes_respuesta
        )

        # Si no hay tool use, devolver respuesta
        if response.stop_reason != "tool_use":
            for block in response.content:
                if hasattr(block, "text"):
                    return block.text

        # Procesar tools
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                resultado = ejecutar_tool(block.name)
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(resultado, ensure_ascii=False)
                })

        # Agregar respuesta del asistente y resultados de tools
        mensajes_respuesta.append({"role": "assistant", "content": response.content})
        mensajes_respuesta.append({"role": "user", "content": tool_results})