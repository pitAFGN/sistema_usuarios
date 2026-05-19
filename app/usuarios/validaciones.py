def validar_nombre(nombre: str) -> str:
    """Comprueba que el nombre no contenga solo espacios en blanco o esté vacío."""
    if not nombre or not nombre.strip():
        raise ValueError("El nombre de usuario no puede estar vacío.")
    return nombre.strip()

def validar_edad(edad_str: str) -> int:
    """Verifica que la edad sea un número entero y esté en un rango lógico."""
    try:
        edad = int(edad_str)
    except ValueError:
        raise ValueError("La edad ingresada debe ser un número entero válido.")
    
    if edad < 0 or edad > 120:
        raise ValueError("La edad debe ser un número realista entre 0 y 120 años.")
    
    return edad