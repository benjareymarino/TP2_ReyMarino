import os
from PIL import Image
def main():
    ruta:str = input("Ingrese la ruta de la imagen: ")
    if not os.path.isfile(ruta):
        return "No se encontró la imagen. Por favor, verifique la ruta e intente nuevamente."
    pantalla:str = input("Seleccione la pantalla (gameboy/crt): ")
    if pantalla == "crt":
        desplazamiento:int = input("Ingrese el desplazamiento de canales (default=3): ")
    elif (pantalla != "gameboy"):
        return "Pantalla inválida. Las opciones son 'gameboy' o 'crt'."
    if desplazamiento.isdecimal():
        if int(desplazamiento) < 0:
            return "El desplazamiento debe ser un número entero positivo."
        else:
            return "El desplazamiento debe ser un número entero positivo."
    salida: str = input("Seleccione la ruta para guardar la imagen procesada: ")