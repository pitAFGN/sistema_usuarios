import sys
from app.config import settings
from app.usuarios import gestor

def mostrar_menu():
    print(f"  {settings.APP_NAME} (v{settings.APP_VERSION})")
    print(f"  Sesión: {settings.ADMIN_USER}")
    print(f"")
    print("1. Registrar nuevo usuario")
    print("2. Listar todos los usuarios")
    print("3. Buscar usuario por nombre")
    print("4. Salir")

def ejecutar():
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción (1-4): ").strip()
        
        if opcion == "1":
            print("\nRegistrar Usuario")
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            email = input("Correo electrónico: ")
            
            try:
                usuario = gestor.registrar_usuario(nombre, edad, email)
                print(f"\n[ÉXITO] '{usuario['nombre']}' fue registrado.")
            except ValueError as e:
                print(f"\n[ERROR DE VALIDACIÓN] {e}")
            except KeyError as e:
                print(f"\n[ERROR DE DUPLICADO] {e}")
                
        elif opcion == "2":
            print("\nLista de Usuarios")
            lista = gestor.listar_usuarios()
            if not lista:
                print("No hay usuarios registrados en el sistema.")
            else:
                for i, u in enumerate(lista, 1):
                    print(f"{i}. {u['nombre']} | {u['edad']} años | {u['email']}")
                    
        elif opcion == "3":
            print("\nBuscar Usuario")
            busqueda = input("Ingresa el nombre a buscar: ")
            usuario = gestor.buscar_usuario(busqueda)
            if usuario:
                print(f"\n[REGISTRO ENCONTRADO]")
                print(f"Nombre: {usuario['nombre']}\nEdad: {usuario['edad']}\nEmail: {usuario['email']}")
            else:
                print(f"\n[INFO] No se encontró a '{busqueda}'.")
                
        elif opcion == "4":
            print(f"\nSaliendo de {settings.APP_NAME}. ¡Buen día!")
            sys.exit()
        else:
            print("\n[AVISO] Opción inválida. Elige un número del 1 al 4.")

if __name__ == "__main__":
    ejecutar()