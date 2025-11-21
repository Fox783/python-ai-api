import pyodbc

def get_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=192.168.54.189;"
        "DATABASE=ProyectoIa;"
        "UID=devops;"
        "PWD=Tecnologia.18;"
        "TrustServerCertificate=yes;"
    )

def ejecutar_query(sql):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.close()
    return rows
