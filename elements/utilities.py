ROJO = "\033[38;5;196m"
VERDE = "\033[32m"
CIAN = "\033[36m"
AMARILLO = "\033[38;5;226m"
NARANJA = "\033[38;5;208m"
GRIS = "\033[90m"
INVERSION = "\033[7m"
RESET = "\033[0m"

import os, shutil
import time
import unicodedata

def normalizar(texto):
    if not isinstance(texto, str):
        return ""
    texto = texto.casefold()
    texto = unicodedata.normalize("NFD",texto)
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return texto.strip()

def print_color(texto,color,end = "\n\n"):
    RESET = "\033[0m"
    print(f"{color}{texto}{RESET}", end=end)

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')