import os

def main():
    ruta:str = input("Ingrese la ruta de la imagen: ")
    pantalla:str = input("Seleccione la pantalla (gameboy/crt): ")
    if pantalla == "crt":
        desplazamiento:int = input("Ingrese el desplazamiento de canales (default=3): ")
        if desplazamiento.isdecimal():
            if int(desplazamiento) < 0:
                return "El desplazamiento debe ser un número entero positivo."
        else:
            return "El desplazamiento debe ser un número entero positivo."