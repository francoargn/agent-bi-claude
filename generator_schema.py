import pyodbc
import json

conn = pyodbc.connect(
    'DRIVER={ODBC Driver 18 for SQL Server};'
    'SERVER=DESKTOP-5S5SQIO;'
    'DATABASE=AdventureWorks2019;'
    'Trusted_Connection=yes;'
    'TrustServerCertificate=yes;'
)
cursor = conn.cursor()

cursor.execute("""
    SELECT t.TABLE_SCHEMA, t.TABLE_NAME, c.COLUMN_NAME, c.DATA_TYPE
    FROM INFORMATION_SCHEMA.TABLES t
    JOIN INFORMATION_SCHEMA.COLUMNS c 
        ON t.TABLE_NAME = c.TABLE_NAME 
        AND t.TABLE_SCHEMA = c.TABLE_SCHEMA
    WHERE t.TABLE_TYPE = 'BASE TABLE'
    ORDER BY t.TABLE_SCHEMA, t.TABLE_NAME, c.ORDINAL_POSITION
""")

schema = {}
for row in cursor.fetchall():
    key = f'{row[0]}.{row[1]}'
    if key not in schema:
        schema[key] = []
    schema[key].append(f'{row[2]} ({row[3]})')

with open("schema.json", "w") as f:
    json.dump(schema, f, indent=2)

print(f"Schema generado con {len(schema)} tablas")