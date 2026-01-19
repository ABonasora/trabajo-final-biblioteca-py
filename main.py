from Clases.libros import Libros
from Clases.prestamos import Prestamos
from Clases.usuarios import Usuarios
from Clases.inventario import Inventario

def registrar_libro():
    titulo = input("Introducir Titulo: ")
    autor = input("Introducir Autor: ")
    genero = input("Introducir Genero: ")
    ano = input("Introducir Año: ")
    libro = Libros(titulo, autor, genero, ano)
    return libro    

def registrar_usuario():
    nombre = input("Nombre del Usuario: ")
    edad = int(input("Edad: "))
    ID = input("ID: ")
    telefono = input("Telefono: ")
    usuario = Usuarios(nombre, edad, ID, telefono)
    return usuario 

def registrar_prestamo (usuario, inventario): 
    nombre_usuario = input ("Nombre del cliente: ")
    usuario = next ((u for u in usuario if u.nombre == nombre_usuario), None)
    if not usuario:
        print("Usuario no registrado")
        return
    
    libros = []
    while True:
        titulo_libro = input("Titulo del Libro (deje vacio para cancelar): ")
        if not titulo_libro:
            break
        libro = next( (l for l in inventario.lista_de_libros if l.titulo == titulo_libro), None )
        
    if libro:
        libros.append(libro)
    else:
        print("Libro no encontrado")
    
    if libros:
        prestamo = Prestamos (usuario, libros)
        prestamo.registrar_prestamo ()
        print ("El prestamos ha sido registrado con exito")
    else:
        print("No se han registrado prestamos de libros")

def mostrar_menu():
    print ("\n -- Menu de gestion Libreria -- ")
    print ("1. Registrar Usuario")
    print ("2. Registrar Libro")
    print ("3. Registrar Prestamo")
    print ("4. Mostrar Usuarios")
    print ("5. Mostrar Libros")
    print ("6. Salir")

def main (): 
    usuarios = []
    libros = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")

        if opcion == "1": 
            usuario = registrar_usuario()
            if usuario: 
                usuarios.append(usuario)
                print ("Usuario registrado con exito!")
        
        elif opcion == "2":
            libro = registrar_libro()
            if libro:
                libros.agregar_libro(libro)
                print ("Libro registrado con exito!")
        
        elif opcion == "3": 
            registrar_prestamo(usuarios,libros)

        elif opcion == "4": 
            for usuario in usuarios: 
                print(usuario.mostrar_informacion())
        
        elif opcion == "5": 
            for libro in libros.lista_de_libros: 
                print(libro.mostrar_informacion())

        elif opcion == "6":
            print ("Saliendo del sistema!")
            break

        else:
            print("Opcion no valida!")
            break

if __name__ == "__main__":
    main()




