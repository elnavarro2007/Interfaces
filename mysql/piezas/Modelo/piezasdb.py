from Modelo.conexion import conectar


def obtener_piezas():
    con = conectar()
    cursor = con.cursor() 
    sql="select * from piezas join tipo on tipo.Id=piezas.tipo" 
    cursor.execute(sql)
    resultado=cursor.fetchall()
    return resultado

def obtener_tipo():
    con = conectar()
    cursor = con.cursor() 
    sql="select * tipo"
    cursor.execute(sql)
    resultado=cursor.fetchall()
    return resultado



