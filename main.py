import os
from src import crt, gameboy

def crear_imagen(ruta:str, pantalla:str, salida:str, desplazamiento=3)->None:
    '''
    Funcion que recibe la ruta de la imagen, el tipo de pantalla, la salida de
    imagen y el desplazamiento si la imagen es crt, edita y guarda la imagen e 
    imprime un mensaje avisando las acciones.

    :ruta: string con la ruta para acceder a la imagen
    :pantalla: string con el nombre de la pantalla para aplicar el filtro
    :salida: string con la ruta de salida de la imagen editada
    :desplazamiento: int con valor default = 3 con el desplazamiento de los colores para crt
    '''

    if pantalla == "gameboy":
        imagen_final = gameboy.filtro_gameboy(ruta)
    else:
        imagen_final = crt.filtro_crt(ruta, desplazamiento)
    imagen_final.save(salida)
    print(f"Imagen guardada en {salida}")

def comprobar_salida(salida:str)->bool:
    '''
    Funcion que recibe la ruta de salida y comprueba que las carpetas de salida sean validas y
    que la extencion de la imagen exista.

    :salida: string con la ruta de la salida de la imagen editada
    '''
    extenciones_validas:tuple = (".png", ".jpg", ".jpeg", ".bmp", "webp", "avif", "gif", "svg")
    extencion:str = os.path.splitext(salida)[1].lower()
    carpeta:str = os.path.dirname(salida)
    carpeta_ok:bool = carpeta == "" or os.path.isdir(carpeta)
    return extencion in extenciones_validas and carpeta_ok

    

def main()->None:
    '''
    Funcion que solicita al usuario la ruta de una imagen, que filtro ponerle y donde almacenarla
    y comprueba que los datos ingresados sean validos, para despues llamar a crear_imagen que ejecuta
    lo ingresado en los inputs.
    '''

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
    while not comprobar_salida(salida):
        print("La ruta es invalida. Por favor, verifique la ruta e intente nuevamente.")
        salida:str = input("Seleccione la ruta para guardar la imagen procesada: ")

    if pantalla == "gameboy":
        crear_imagen(ruta, pantalla, salida)
    else:
        crear_imagen(ruta, pantalla, salida, int(desplazamiento))


if __name__ == "__main__": 
    main()