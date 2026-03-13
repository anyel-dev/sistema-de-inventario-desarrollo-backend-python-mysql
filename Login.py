from conexion import conectar_db
from conexion import Error


#CREAR TABLA USUARIOS
def crear_tabla_usuarios():
    
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS usuarios(
            id INT AUTO_INCREMENT PRIMARY KEY,
            usuario VARCHAR(50) NOT NULL UNIQUE,
            password  VARCHAR(250) NOT NULL
            )
            """)
        conexion.commit()
        print("Tabla Creada Correctamente")
        cursor.close()
        conexion.close()

#REGISTRO DE USUARIOS
def registrar_usuarios():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        try:
            print("\n----REGISTRAR USUARIO----")
            
            usuario = input("usuario: ")
            password = input("password: ")
            sql = "INSERT INTO usuarios (usuario, password) VALUES (%s, %s)"
            cursor.execute(sql, (usuario, password))
            print("USUARIO REGISTRADO CORRECTAMENTE")
            

        except Error as e:
            print("Error al Registrar el Usuario, e")
        finally:
            cursor.close()
            conexion.close()

#LOGUEARSE PARA ENTRAR AL SISTEMA
def login_in():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        print("\n----ENTRAR AL SISTEMA----")
        usuario = input("usuario: ")
        password = input("password: ")
        sql = "SELECT * FROM usuarios WHERE usuario=%s AND password=%s"
        cursor.execute(sql, (usuario, password))
        
        
        usuario = cursor.fetchone()
        cursor.close()
        conexion.close()

        if usuario:
            print("BIENVENIDO", usuario)
            return True
        else:
            print("USUARIO O CONTRASENA INCORRECTA")
            exit
    
crear_tabla_usuarios()




