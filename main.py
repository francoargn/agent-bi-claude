from data_loader import cargar_excel, cargar_sql, dataframe_a_texto
from claude_client import preguntar

# --- Cargá tus datos ---
# Opción A: Excel
#df = cargar_excel("Ventas")  # nombre de la hoja

# Opción B: SQL Server
df = cargar_sql("""
    SELECT p.codigo_pedido, p.fecha_pedido, p.estado,
           c.nombre_cliente, c.pais,
           dp.cantidad, dp.precio_unidad,
           pr.nombre AS producto
    FROM pedido p
    JOIN cliente c ON p.codigo_cliente = c.codigo_cliente
    JOIN detalle_pedido dp ON p.codigo_pedido = dp.codigo_pedido
    JOIN producto pr ON dp.codigo_producto = pr.codigo_producto
""")
contexto = dataframe_a_texto(df)

# --- Loop de preguntas ---
print("=== Claude + Power BI ===")
print("Escribí 'salir' para terminar\n")

while True:
    pregunta = input("Tu pregunta: ")
    if pregunta.lower() == "salir":
        break
    
    respuesta = preguntar(pregunta, contexto)
    print(f"\nClaude: {respuesta}\n")
    print("-" * 50)