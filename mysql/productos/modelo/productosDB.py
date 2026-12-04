from modelo.conexion import conectar

def obtener_productos():

    con = conectar()
    cursor = con.cursor()
    sql="SELECT * FROM productos JOIN marcas ON marcas.Id=productos.marca JOIN categorias ON categorias.id = productos.categoria"
    cursor.execute(sql)
    resultado = cursor.fetchall() 
    return resultado

def obtener_categoria():
    con = conectar()
    cursor = con.cursor()
    sql="SELECT * FROM categorias"
    cursor = con.cursor()
    cursor.execute(sql)
    resultado = cursor.fetchall()
    return resultado

def obtener_marca():
    con = conectar()
    cursor = con.cursor()
    sql="SELECT * FROM marcas"
    cursor = con.cursor()
    cursor.execute(sql)
    resultado = cursor.fetchall()
    return resultado