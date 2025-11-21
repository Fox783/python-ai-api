import pyodbc

def get_connection():
    return (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=192.168.54.189;"
        "DATABASE=ProyectoIa;"
        "UID=devops;"
        "PWD=Tecnologia.18;"
        "TrustServerCertificate=yes;"
        "Encrypt=yes;"
    )


def ejecutar_query(sql):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.close()
    return rows
