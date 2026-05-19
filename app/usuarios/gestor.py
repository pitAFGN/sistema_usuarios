from app.usuarios.validaciones import validar_nombre, validar_edad

# Nuestra base de datos simulada
usuarios_db = []

def registrar_usuario(nombre: str, edad_str: str, email: str) -> dict:
    """Pasa los datos por el filtro de validación y los almacena."""
    nombre_valido = validar_nombre(nombre)
    edad_valida = validar_edad(edad_str)
    
    # Validamos que no existan duplicados
    if buscar_usuario(nombre_valido):
        raise KeyError(f"El usuario '{nombre_valido}' ya se encuentra registrado.")
    
    nuevo_usuario = {
        "nombre": nombre_valido,
        "edad": edad_valida,
        "email": email.strip()
    }
    
    usuarios_db.append(nuevo_usuario)
    return nuevo_usuario

def listar_usuarios() -> list:
    """Retorna todos los usuarios guardados."""
    return usuarios_db

def buscar_usuario(nombre: str) -> dict or None:
    """Busca un usuario ignorando mayúsculas o minúsculas."""
    for usuario in usuarios_db:
        if usuario["nombre"].lower() == nombre.strip().lower():
            return usuario
    return None