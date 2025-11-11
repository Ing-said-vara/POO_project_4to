from database import crear_conexion

def ver_productos():
    conexion = crear_conexion()
    if not conexion:
        return []
    
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos")
    resultado = cursor.fetchall()
    conexion.close()
    return resultado

def agregar_producto(nombre_producto, stock, descripcion, precio, marca, proveedor):
    conexion = crear_conexion()
    if not conexion:
        return False
    
    try:
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO productos (nombre_usuario, stock, descripcion, precio, marca, proveedor) VALUES (%s, %s)", (nombre_producto, stock, descripcion, precio, marca, proveedor))
        conexion.commit()
        conexion.close()
        return True
    except Exception as e:
        print(f"Error al crear un producto. Tipo de error {e}")
        return False

def actualizar_producto(id_usuario, new_usuario, new_password):
    conexion = crear_conexion()
    if not conexion:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute("UPDATE usuarios SET usuario = %s, password = %s WHERE id = %s", (new_usuario, new_password, id_usuario))
        conexion.commit()
        conexion.close()
        return True
    except Exception as e:
        print(f"Error al actualizar usuario. Tipo de error: {e}")
        return False

def eliminar_usuarios(id_usuario):
    conexion = crear_conexion()
    if not conexion:
        return False
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM usuarios WHERE id = %s", (id_usuario,))
        conexion.commit()
        conexion.close()
        return True
    except Exception as e:
        print(f"Error al eliminar usuario. Tipo de error: {e}")
        return False
