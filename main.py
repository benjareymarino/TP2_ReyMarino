import os
from src import crt, gameboy

def crear_imagen(ruta:str, pantalla:str, salida:str, desplazamiento=3)->None:
    '''
    Funcion
    '''

    if pantalla == "gameboy":
        imagen_final = gameboy.filtro_gameboy(ruta)
    else:
        imagen_final = crt.filtro_crt(ruta, desplazamiento)
    imagen_final.save(salida)
    print(f"Imagen guardada en {salida}")
'''
def comprobar_extension(salida:str)->bool:
    extenciones_validas:tuple = (".png", ".jpg", ".jpeg", ".bmp", )
    '''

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
        desplazamiento:str = input("Ingrese el desplazamiento de canales (default=3): ")
        if desplazamiento == "":
            desplazamiento = "3"
        while not desplazamiento.isdecimal():
            print("El desplazamiento debe ser un número entero positivo.")
            desplazamiento:int = input("Ingrese el desplazamiento de canales (default=3): ")
            if desplazamiento == "":
                desplazamiento = 3

    salida:str = input("Seleccione la ruta para guardar la imagen procesada: ")
    carpeta = os.path.dirname(salida)
    while carpeta != "" and not os.path.isdir(carpeta):
        print("La ruta es invalida. Por favor, verifique la ruta e intente nuevamente.")
        salida:str = input("Seleccione la ruta para guardar la imagen procesada: ")
        carpeta:str = os.path.dirname(salida)

    if pantalla == "gameboy":
        crear_imagen(ruta, pantalla, salida)
    else:
        crear_imagen(ruta, pantalla, salida, int(desplazamiento))


if __name__ == "__main__": 
    main()