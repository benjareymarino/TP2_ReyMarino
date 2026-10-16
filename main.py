import os
from PIL import Image, ImageDraw
from src import crt, gameboy
def crear_imagen(ruta:str, pantalla:str, salida:str, desplazamiento=3):
    if pantalla == "gameboy":
        imagen_final = gameboy.filtro_gameboy(ruta)
    else:
        imagen_final = crt.filtro_crt(ruta, desplazamiento)

    ruta_final = os.path.join(ruta)
    imagen_final.save(ruta_final)
    print(f"La imagen fue guardada en {ruta}")

def main():
    ruta:str = input("Ingrese la ruta de la imagen: ")
    if not os.path.isfile(ruta):
        return "No se encontró la imagen. Por favor, verifique la ruta e intente nuevamente."
    pantalla:str = input("Seleccione la pantalla (gameboy/crt): ")
    if pantalla == "crt":
        desplazamiento:int = input("Ingrese el desplazamiento de canales (default=3): ")
        if desplazamiento.isdecimal():
            if desplazamiento == "":
                desplazamiento = 3
            elif int(desplazamiento) < 0:
                return "El desplazamiento debe ser un número entero positivo."
            else:
                return "El desplazamiento debe ser un número entero positivo."
    elif (pantalla != "gameboy"):
        return "Pantalla inválida. Las opciones son 'gameboy' o 'crt'."
    salida:str = input("Seleccione la ruta para guardar la imagen procesada: ")
    if not os.path.exists(salida):
        os.makedirs(salida)
    
main()