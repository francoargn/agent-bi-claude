import json

def cargar_schema():
    with open("schema.json", "r") as f:
        schema = json.load(f)
    
    texto = "ESTRUCTURA COMPLETA DE LA BASE DE DATOS AdventureWorks2019:\n\n"
    for tabla, columnas in schema.items():
        texto += f"Tabla: {tabla}\n"
        texto += "Columnas: " + ", ".join(columnas) + "\n\n"
    
    return texto