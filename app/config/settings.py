import os
from dotenv import load_dotenv
from pathlib import Path

# Calculamos la ruta de la raíz del proyecto dinámicamente
BASE_DIR = Path(__file__).resolve().parent.parent.parent
dotenv_path = BASE_DIR / '.env'

# Cargamos el archivo .env si existe
if dotenv_path.exists():
    load_dotenv(dotenv_path)
else:
    load_dotenv()

# Guardamos las variables en constantes globales
APP_NAME = os.getenv("APP_NAME", "Sistema General")
APP_VERSION = os.getenv("APP_VERSION", "1.0")
ADMIN_USER = os.getenv("ADMIN_USER", "admin")