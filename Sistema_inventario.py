from conexion import conectar_db
from conexion import conectar_servidor
from conexion import Error


from Login import registrar_usuarios
from Login import login_in
    

#CREACION DE LA BASE DE DATOS
def crear_database():
    conexion = conectar_servidor()  
    if conexion:
        cursor = conexion.cursor()  
        cursor.execute("CREATE DATABASE IF NOT EXISTS inventario_db")
        #print("Base de datos Creatda correctamente")
        cursor.close()  
        conexion.close() 

#CREAR TABLA productos
def crear_tabla():
    conexion = conectar_db() #Conectando con la base de datos
    if conexion: 
        cursor = conexion.cursor() 
        cursor.execute("""           
            CREATE TABLE productos(
                id INT IDENTITY(1,1) PRIMARY KEY,
                nombre VARCHAR(100) NOT NULL,
                cantidad INT NOT NULL,
                precio DECIMAL(10,2) NOT NULL,
                fecha_registro DATE DEFAULT GETDATE() #Fecha por default la del sistema
            )
            """)
        #print("TABLA CREADA Y VERIFICADA")
        cursor.close()
        conexion.close()

#CRUD (CREATE- READ- UPDATE- DELETE)
def agregar_productos(): 
    conexion = conectar_db() 
    if conexion:
        cursor = conexion.cursor() 
        try:
            print("\n----AGREGAR PRODUCTO-----")
            nombre = input("Nombre: ") 
            cantidad = int(input("Cantidad: ")) 
            precio = float(input("Precio: "))
            sql = "INSERT INTO productos (nombre, cantidad, precio) VALUES (%s, %s, %s)" 
            valores = (nombre, cantidad, precio) 
            cursor.execute(sql, valores)
            conexion.commit() 
            print("\n Productos agregados Coreectamente")
        except Error as e:
            print("Error al introducir") 
        finally: 
            cursor.close()
            conexion.close()

#LISTAR PRODUCTOS
def listar_productos():
    conexion = conectar_db()  
    if conexion: 
        cursor = conexion.cursor() 
        cursor.execute("SELECT * FROM productos") 
        productos = cursor.fetchall() 
        print("\n-------INVENTARIO--------")
        print("-" * 50) 
        for p in productos: 
            print(f"\n ID: {p[0]} | {p[1]} | Cant: {p[2]} | $: {p[3]}")  #Muestra cada uno de los productos organizados segun su indice
            cursor.close() 
            conexion.close() 

#ACTUALIZAR PRODUCTOS
def actualizar_productos():
    conexion = conectar_db() 
    if conexion:
        cursor = conexion.cursor()
        try: #se ejecuta todo lo que esta dentro del try en dado caso de no haber errores
            print("\n -----ACTUALIZAR PRODUCTOS-----")
            id_producto = int(input("Introduzca el ID del producto a Actualizar: ")) 
            nueva_cantidad = int(input("Introduzca la Nueva Cantidad: "))
            nuevo_precio = float(input("Introduzca el Nuevo Precio: ")) 
            sql = "UPDATE productos SET cantidad=%s, precio=%s WHERE id=%s" #Query para acualizar la cantidad y precion de un producto a travez de su ID
            valores = (nueva_cantidad, nuevo_precio, id_producto ) 
            cursor.execute(sql, valores) 
            conexion.commit() 
            if cursor.rowcount > 0: #Condicional para correr el cursor en los indices de los productos cuando sean mayor a 0, si el id que colocas es 0 o menor imprime error
                print("\n Producto Actualizado Correctamente") 
                print("El ID no Existe") #Si esta fuera de los indices de los productos
        except Exception as e:
            print("Error al actualizar el producto", e) 
        finally:
            cursor.close()
            conexion.close()

#Eliminar Producto
def eliminar_producto():
    conexion = conectar_db() 
    cursor = conexion.cursor()  
    try: 
        if conexion: 
            print("\n -----ELIMINAR PRODUCTO-----")
            id_producto = int(input("Introduzca el ID del Producto a Eliminar: ")) 
            cursor.execute("DELETE FROM productos WHERE id=%s", (id_producto,)) #Query para eliminar el producto desde la tabla a travez del ID 
            conexion.commit() 
            if cursor.rowcount > 0: 
                print("\n Producto Eliminado Correctamente")
            else: 
                print("Error, El ID no Existe")
    except Exception as e:
        print("Error al Eliminar el producto, e") 
    finally:
        cursor.close()
        conexion.close()

#Buscar Producto
def buscar_producto(): 
    conexion = conectar_db()                                    
    if conexion:  
        print("\n -----BUSCAR PRODUCTO-----")
        cursor = conexion.cursor()  
        nombre = input("Introduzca el nombre del producto: ") 
        termino_busqueda = f"%{nombre}%" #Busqueda a traves del nombre del producto
        query = ("SELECT * FROM productos WHERE nombre LIKE %s") 
        cursor.execute(query, (termino_busqueda,)) 
        productos = cursor.fetchall() #El cursor muestra todo lo encontrado en la busqueda
        if productos:  
            for p in productos: #Bucle for para iterar en productos
                print(f"\n ID: {p[0]} | Nombre: {p[1]} | Cantidad: {p[2]} | Precio: {p[3]}") #Imprimir los valores a traves de sus Indices
                
                cursor.close()
                conexion.close() 
        else: 
            print(f"El Nombre: {nombre} No Existe")

#ELIMINAR USUARIO
def eliminar_usuario():
    conexion = conectar_db()
    try:
        if conexion:
            print("----ELIMINAR USUARIO-----")
            cursor = conexion.cursor()
            id_usuario = int(input("Introduzca el ID del Usuario a Eliminar:"))
            cursor.execute ("DELETE FROM usuarios WHERE id=%s", (id_usuario,))
            conexion.commit()
            if cursor.rowcount > 0:
                print("Usuario eliminado Correctamente")
            else:
                print("El Usuario no Existe")
    except Error as e:
        print("Usuario no Eliminado")
    finally:
        cursor.close()
        conexion.close()

def ver_usuarios():
    conexion = conectar_db()
    if conexion:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM usuarios")
        resultados = cursor.fetchall()
        print("/n -----USUARIOS REGISTRADOS----")
        print("--" * 20)
        for R in resultados:
            print(f"/n ID: {R[0]}| USUARIO: {R[1]}| CONTRASENA: {R[2]}")
            conexion.close()
            cursor.close()





#MENU
def menu(): #Funcion Menu
    while True: #Mienntras se cumpla/Sea verdadera imprimira el menu en ciclos cuando termine el ciclo o deje de cumplirse retornara nuevamente 
        print("\n ------SISTEMA DE INVENTARIO-------")
        print("1. AGREGAR PRODUCTO")
        print("2. LISTAR PRODUCTO")
        print("3. ACTUALIZAR PRODUCTO")
        print("4. ELIMINAR PRODUCTO")
        print("5. BUSCAR PRODUCTO")
        print("6. ELIMINAR USUARIO")
        print("7. REGISTRAR USUARIO")
        print("8. VER USUARIOS REGISTRADOS")
        print("9. SALIR DEL SISTEMA")


        opcion = input("SELECCIONE UNA OPCION (1/9): ") 
        if opcion == "1": 
            agregar_productos()
        elif opcion == "2":
            listar_productos()
        elif opcion == "3":
            actualizar_productos()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            buscar_producto()
        elif opcion == "6":
            eliminar_usuario()
        elif opcion == "7":
            registrar_usuarios()
        elif opcion == "8":
            ver_usuarios()
        elif opcion == "9":
            print("SALIENDO DEL SISTEMA")
            break #Salida del bucle
        else: 
            print("OPCION NO VALIDA")

        
    
#Motor Principal del Programa 
if __name__ == "__main__":
    crear_database() 
    crear_tabla() 
"""
ESTO PERMITE LA ENTRADA AL SISTEMA, ESTA LLAMADA A LA FUNCION LOGIN_IN , SI EL USUARIO YA ESTA REGISTRADO
EN LA TABLA DE REGISTRO, LE DARA ACCESO AL MENU, EN DADO CASO DE QUE EL USUARIO NO ESTE REGISTRADO
NO PODRA ENTRAR AL MENU DONDE ESTA EL CRUD, TENDRA QUE PEDIR ACCESO A UNO DE LOS USUARIOS YA REGISTRADO
"""
if login_in(): 
    menu() # Llamada del menu
else:
    exit()
    






    
        