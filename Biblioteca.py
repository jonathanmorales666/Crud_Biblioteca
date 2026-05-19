# Jonathan Gabriel Morales Torres
# Crud #2
import mysql.connector
conexion = mysql.connector.connect(
    host= "localhost",
    user ="root",
    password="123456789",
    database = "biblioteca_db"
)
cursor = conexion.cursor()
def activar():
    print("\n -- Bienvenido al sistema de biblioteca -- ")
    while True:
        print("Seleccione lo que desea hacer")
        print("1. Agregar un libro")
        print("2. Eliminar un libro")
        print("3. Mostrar catálogo de libros")
        print("4. Salir")
        op = int(input("R//: "))

        if op == 1: #añadir un libro
            n_b = input("Escriba el nombre de su libro: ").strip()
            if n_b:
                sql = "INSERT INTO libros (nombre) values (%s)"
                values = (n_b,)
                cursor.execute(sql, values)
                conexion.commit()
                print(f"Libro {n_b} añadido con éxito \n")
            else:
                print("Error al añadir tu libro... intenta después")
        elif op == 2: #eliminar un libro
             o_b = input("Ingrese el libro a eliminar: ").strip()
             sql = "DELETE FROM libros Where NOMBRE = %s"
             values = (o_b,)
             cursor.execute(sql, values)
             conexion.commit()
             if cursor.rowcount > 0:
                 print(f"Libro {o_b} eliminado con éxito")
             else:
                 print("Error, intente después")
        elif op == 3:
            cursor.execute("SELECT id, nombre FROM libros")
            libros = cursor.fetchall()
            if len(libros) == 0:
                print("No tiene libros, añada uno¡")
            else:
                print("\nCatalogo de libros: ")
                for libro in libros:
                    print(f"Libro #{libro[0]}. {libro[1]}")
        elif op == 4:
            print("Gracias por visitar nuestro sistema. adiós :)")
            cursor.close()
            conexion.close()
            break
        else:
            print("Opción inválida. ingrese del 1 al 4\n ")

