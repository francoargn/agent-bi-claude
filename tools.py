import json

with open("reglas_negocio.json", "r", encoding="utf-8") as f:
    REGLAS = json.load(f)

def get_reglas_inventario():
    return REGLAS["rotacion_inventario"]

def get_periodos_fiscales():
    return REGLAS["periodos_fiscales"]

def get_kpis_objetivo():
    return REGLAS["kpis_objetivo"]

def get_clasificacion_clientes():
    return REGLAS["clasificacion_clientes"]

def get_reglas_ticket_promedio():
    return REGLAS["ticket_promedio"]

TOOLS_DEFINITION = [
    {
        "name": "get_reglas_inventario",
        "description": "Obtiene las reglas de rotación mínima de inventario por categoría de producto. Llamar cuando el usuario pregunte sobre inventario, stock, rotación o productos.",
        "input_schema": {"type": "object", "properties": {}, "required": []}
    },
    {
        "name": "get_periodos_fiscales",
        "description": "Obtiene los períodos fiscales de la empresa. Llamar cuando el usuario pregunte sobre trimestres, períodos, años fiscales o temporalidad.",
        "input_schema": {"type": "object", "properties": {}, "required": []}
    },
    {
        "name": "get_kpis_objetivo",
        "description": "Obtiene los KPIs objetivo de la empresa como ticket promedio meta y margen mínimo. Llamar cuando el usuario pregunte sobre KPIs, objetivos, metas o rendimiento.",
        "input_schema": {"type": "object", "properties": {}, "required": []}
    },
    {
        "name": "get_clasificacion_clientes",
        "description": "Obtiene las reglas de clasificación de clientes en VIP, Regular, En riesgo y Nuevo. Llamar cuando el usuario pregunte sobre clientes, segmentación o clasificación.",
        "input_schema": {"type": "object", "properties": {}, "required": []}
    },
    {
        "name": "get_reglas_ticket_promedio",
        "description": "Obtiene las reglas y umbrales del ticket promedio. Llamar SIEMPRE que se mencione ticket promedio, valor de compra o monto por orden.",
        "input_schema": {"type": "object", "properties": {}, "required": []}
    }
]

def ejecutar_tool(nombre: str):
    if nombre == "get_reglas_inventario":
        return get_reglas_inventario()
    elif nombre == "get_periodos_fiscales":
        return get_periodos_fiscales()
    elif nombre == "get_kpis_objetivo":
        return get_kpis_objetivo()
    elif nombre == "get_clasificacion_clientes":
        return get_clasificacion_clientes()
    elif nombre == "get_reglas_ticket_promedio":
        return get_reglas_ticket_promedio()