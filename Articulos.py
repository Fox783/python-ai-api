# productos.py
from fastapi import APIRouter, HTTPException
import pyodbc
from db import get_connection

router = APIRouter(prefix="/api", tags=["Articulos"])

# Función para conectar a la base de datos
def conectar_bd():
    try:
        conn = pyodbc.connect(get_connection())
        return conn
    except Exception as e:
        print(f"Error al conectar a la base de datos: {e}")
        raise HTTPException(status_code=500, detail="Error al conectar a la base de datos")
        
@router.post("/productos/")
def insertar_producto(nombre: str, precio: float):
    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("EXEC Sp_InsertProducto ?, ?", (nombre, precio))
        conexion.commit()
        return {"mensaje": "Producto insertado correctamente"}
    except Exception as e:
        print(f" Error al insertar producto: {e}")
        raise HTTPException(status_code=500, detail=f"Error al insertar producto: {str(e)}")
    finally:
        conexion.close()

@router.get("/Articulos/")
def get_Articulos():
    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("EXEC sp_GetArticulos")
        articulos = cursor.fetchall()

        return [
            {
                "Id": p.Id,
                "Codigo": p.Codigo,
                "Descripcion": p.Descripcion,
                "UltimoCosto": float(p.UltimoCosto),
                "FechaUltimoCosto": str(p.FechaUltimoCosto),
                "PrecioVenta": float(p.PrecioVenta),
                "FechaRegistro": str(p.FechaRegistro),
                "FechaActualiza": str(p.FechaActualiza)
            }
            for p in articulos
        ]

    except Exception as e:
        print(f"Error al obtener productos: {e}")
        raise HTTPException(status_code=500, detail=f"Error al obtener productos: {str(e)}")
    finally:
        conexion.close()


@router.put("/productos/{producto_id}/")
def actualizar_producto(producto_id: int, nombre: str, precio: float):
    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("EXEC Sp_UpdateProducto ?, ?, ?", (producto_id, nombre, precio))
        conexion.commit()
        return {"mensaje": "Producto actualizado correctamente"}
    except Exception as e:
        print(f" Error al actualizar producto: {e}")
        raise HTTPException(status_code=500, detail=f"Error al actualizar producto: {str(e)}")
    finally:
        conexion.close()

@router.delete("/productos/{producto_id}/")
def eliminar_producto(producto_id: int):
    conexion = conectar_bd()
    cursor = conexion.cursor()

    try:
        cursor.execute("EXEC Sp_DeleteProducto ?", (producto_id,))
        conexion.commit()
        return {"mensaje": "Producto eliminado correctamente"}
    except Exception as e:
        print(f" Error al eliminar producto: {e}")
        raise HTTPException(status_code=500, detail=f"Error al eliminar producto: {str(e)}")
    finally:
        conexion.close()
