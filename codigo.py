import mysql.connector

def conectar_tienda():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="jerson132007", 
        database="tienda_gaming"
    )

def menu_amigo():
    while True:
        print("\n--- 🎮 CONTROL DE INVENTARIO GAMING ---")
        print("1. Ver Inventario")
        print("2. Registrar Juego Nuevo")
        print("3. Cambiar Precio")
        print("4. Eliminar del Sistema")
        print("5. Salir")
        
        opcion = input("¿Qué desea hacer?: ")

        if opcion == "1":
            db = conectar_tienda()
            cursor = db.cursor()
            cursor.execute("SELECT * FROM juegos")
            for j in cursor.fetchall(): print(f"ID: {j[0]} | Título: {j[1]} | Precio: ${j[2]}")
            db.close()

        elif opcion == "2":
            tit = input("Nombre del juego: ")
            pre = input("Precio: ")
            db = conectar_tienda()
            cursor = db.cursor()
            cursor.execute("INSERT INTO juegos (titulo, precio) VALUES (%s, %s)", (tit, pre))
            db.commit()
            print("✨ Juego registrado con éxito.")
            db.close()

        elif opcion == "3":
            id_j = input("ID del juego a modificar: ")
            n_pre = input("Nuevo precio: ")
            db = conectar_tienda()
            cursor = db.cursor()
            cursor.execute("UPDATE juegos SET precio = %s WHERE id = %s", (n_pre, id_j))
            db.commit()
            print("💰 Precio actualizado.")
            db.close()

        elif opcion == "4":
            id_j = input("ID del juego a borrar: ")
            db = conectar_tienda()
            cursor = db.cursor()
            cursor.execute("DELETE FROM juegos WHERE id = %s", (id_j,))
            db.commit()
            print("🗑️ Juego eliminado.")
            db.close()

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

if __name__ == "__main__":
    menu_amigo()