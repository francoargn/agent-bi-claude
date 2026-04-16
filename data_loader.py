import pandas as pd
import pyodbc
from config import SQL_SERVER, SQL_DATABASE, SQL_DRIVER, EXCEL_PATH

def cargar_excel(sheet=None):
    return pd.read_excel(EXCEL_PATH, sheet_name=sheet or 0)

def cargar_sql(query):
    conn_str = (
        f"DRIVER={{{SQL_DRIVER}}};"
        f"SERVER={SQL_SERVER};"
        f"DATABASE={SQL_DATABASE};"
        "Trusted_Connection=yes;"
        "TrustServerCertificate=yes;"
    )
    conn = pyodbc.connect(conn_str)
    df = pd.read_sql(query, conn)
    df = df.fillna("")  # reemplaza NaN por texto vacío
    return df

def dataframe_a_texto(df, max_filas=50):
    """Convierte un DataFrame a texto para mandarle a Claude como contexto"""
    resumen = f"Columnas: {list(df.columns)}\n"
    resumen += f"Total filas: {len(df)}\n\n"
    resumen += df.head(max_filas).to_string(index=False)
    return resumen