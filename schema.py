SQL_SCHEMA = """
Tablas:

Usuarios:
 - id INT (PK)
 - nombre NVARCHAR(50)
 - edad INT
 - ciudad NVARCHAR(50)

Pedidos:
 - id INT (PK)
 - usuario_id INT (FK -> Usuarios.id)
 - fecha DATE
 - total MONEY

Productos:
 - id INT (PK)
 - nombre NVARCHAR(50)
 - precio MONEY

Stored Procedures:
 - sp_ventas_por_usuario @UserId INT
"""
