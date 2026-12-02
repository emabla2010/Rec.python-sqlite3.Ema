import sqlite3  # Importa el módulo para trabajar con bases de datos

# a) Conexión y tabla
conexion = sqlite3.connect("feria.db")  # conecta a la base de datos o la cre
cursor = conexion.cursor()  #  Permite ejecutar comandos SQL
cursor.execute("""
    CREATE TABLE IF NOT EXISTS intentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        jugador TEXT NOT NULL,
        puntos INTEGER
    )
""")  # IF NOT EXISTS: solo crea la tabla si no existe; id se autoincrementa; jugador no puede ser nulo
conexion.commit()  # confirma los cambios en el archivo

# b) Menú y repetición
opcion = ""  # Inicializa la variable
while opcion != "4":  # Repite hasta elegir salir
    print("\n--- MENÚ ---")  # muesrta el meenu
    print("1. Registrar un intento")
    print("2. Ver todos los intentos")
    print("3. Consultar el total de intentos")
    print("4. Salir")
    opcion = input("Elegí una opción: ")  # Pide una opción al usuario
   
    if opcion == "1": # Si elige registrar un intento
        # c) Registro y decisiones
        nombre = input("Nombre del jugador: ")  # pide el nombre
        puntaje = int(input("Puntaje (0 a 10): "))  # Pide el puntaje y lo convierte a entero
       
        if 0 <= puntaje <= 10:  # Comprueba que esté entre 0 y 10
            cursor.execute("INSERT INTO intentos (jugador, puntos) VALUES (?, ?)", (nombre, puntaje))  # Inserta los datos
            conexion.commit()   # Guarda el registro
           
            if puntaje >= 6:  #Si el puntaje es 6 o más
                print("Desafío superado")  # 6 o más
            else:  # Si es menor que 6
                print("Seguí practicando")  # menos de 6
        else:
            print("Error: el puntaje debe estar entre 0 y 10. No se guardó.")  # fuera de rango: no hay INSERT

   
    elif opcion == "2": # Si elige ver todos los intentos
        
        cursor.execute("SELECT id, jugador, puntos FROM intentos")  # Consulta todos los registros
        for fila in cursor.fetchall():  # Recorre todos los resultados
            print(f"ID: {fila[0]} | Jugador: {fila[1]} | Puntos: {fila[2]}")  # Muestra los datos


    elif opcion == "3":  # Si elige consultar el total
        cursor.execute("SELECT COUNT(*) FROM intentos")  #  Cuenta los registros
        print("Total de intentos:", cursor.fetchone()[0])   # Muestra el total

    elif opcion == "4":  # Si elige salir
        print("Saliendo...")   # Muestra un mensaje de despedida

    else:
        print("Opción no válida")  # cualquier otra entrada; vuelve al menú

# e) Cierre
conexion.close()  # cierra la conexión al salir

# Persistencia: los datos siguen guardados en feria.db aunque cerremos y volvamos a ejecutar el programa.