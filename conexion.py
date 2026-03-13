import mysql.connector #Importar mysql desde wampserver
from mysql.connector import Error #desde mysql importar error por si hay fallas de conex.


#CONECTAR AL SERVIDOR PARA LA BASE DE DATOS EN MYSQL WAMPSERVER
def conectar_servidor():
    try:  #detectar errores 
        conexion = mysql.connector.connect( #haciendo conexion con el servidor
        host = "localhost",
        user = "root",
        port = 3306,
        password = "",
        )
        return conexion
    except Error as e:    #detectar errores
        print ("Error al conectar al servidor:, e")
        return None
    

#CONEXION ESPECIFICA A BASE DE DATOS
def conectar_db():
    try:
        conexion = mysql.connector.connect(
        host = "localhost",
        user = "root",
        port = 3306,
        password = "",
        database = "inventario_db"
        )
        return conexion
    except Error as e:
        print ("Error al conectar a la base de datos:, e")
        return None