import os
from src import crt, gameboy

def crear_imagen(ruta:str, pantalla:str, salida:str, desplazamiento=3)->None:
    if pantalla == "gameboy":
        imagen_final = gameboy.filtro_gameboy(ruta)
    else:
        imagen_final = crt.filtro_crt(ruta, desplazamiento)

    ruta_final = os.path.join(ruta)
    imagen_final.save(ruta_final)
    print(f"La imagen fue guardada en {salida}")

def main()->None:
    ruta:str = input("Ingrese la ruta de la imagen: ")
    while not os.path.isfile(ruta):
        print("No se encontró la imagen. Por favor, verifique la ruta e intente nuevamente.")
        ruta:str = input("Ingrese la ruta de la imagen: ")
    pantalla:str = input("Seleccione la pantalla (gameboy/crt): ")
    while pantalla not in ["gameboy", "crt"]:
        print("Pantalla inválida. Las opciones son 'gameboy' o 'crt'.")
        pantalla:str = input("Seleccione la pantalla (gameboy/crt): ")
    if pantalla == "crt":
        desplazamiento:int = input("Ingrese el desplazamiento de canales (default=3): ")
        if desplazamiento == "":
            desplazamiento = 3
        while (not desplazamiento.isdecimal()) or (int(desplazamiento) < 0):
            print("El desplazamiento debe ser un número entero positivo.")
            desplazamiento:int = input("Ingrese el desplazamiento de canales (default=3): ")
            if desplazamiento == "":
                desplazamiento = 3
    salida:str = input("Seleccione la ruta para guardar la imagen procesada: ")
    while not os.path.exists(salida):
        print("La ruta es invalida. Por favor, verifique la ruta e intente nuevamente.")
        salida:str = input("Seleccione la ruta para guardar la imagen procesada: ")
    crear_imagen(ruta, pantalla, salida, int(desplazamiento))
    
main()