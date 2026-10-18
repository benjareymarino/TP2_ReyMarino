from PIL import Image
import numpy as np
from src import insertar_imagen

def desplazamiento_canal(R:np.ndarray,G:np.ndarray,B:np.ndarray, desplazamiento:int)->np.ndarray:
    '''
    Funcion que recibe 3 matrices con los colores en RGB de la imagen y el desplazamiento de la 
    imagen y crea una nueva matriz con el desplazamiento y las scanlines aplicadas.

    :R: matriz np.ndarray con los datos  de la intensidad roja de cada pixel de la imagen original
    :G: matriz np.ndarray con los datos  de la intensidad verde de cada pixel de la imagen original
    :B: matriz np.ndarray con los datos  de la intensidad azul de cada pixel de la imagen original
    :desplazamiento: int con el desplazamiento de los pixeles rojos a izquierda y azules a derecha    
    '''
    nueva_matriz:list = []
    for y in range(240):
        fila:list = []
        for x in range(320):
            red:int = R[y,x]
            green:int = G[y,x]
            blue:int = B[y,x]
            if x - desplazamiento >= 0:
                red:int = R[y, x- desplazamiento]
            if x + desplazamiento < 320:
                blue:int = B[y, x + desplazamiento]
            if (y%2) == 0:
                red:int = red//2
                green:int = green//2
                blue:int = blue//2
            fila.append([red,green,blue])
        nueva_matriz.append(fila)
    return np.array(nueva_matriz, dtype = np.uint8)


def filtro_crt(ruta:str, desplazamiento:int)->Image.Image:
    '''
    Funcion que recibe la ruta para acceder a la imagen y el deslazamiento de la imagen, que llama
    a funciones para editar la imagen, ponerla en una mascara y devolverla.

    :ruta: string con la ruta de acceso de la imagen original
    :desplazamiento: int con la cantidad de pixeles a desplazar
    '''
    imagen_original:Image.Image = Image.open(ruta)
    imagen:Image.Image = imagen_original.resize((320,240)).convert("RGB")
    matriz_colores:np.ndarray = np.array(imagen).astype(np.int32)
    R:np.ndarray = matriz_colores[:, :, 0]
    G:np.ndarray = matriz_colores[:, :, 1]
    B:np.ndarray = matriz_colores[:, :, 2]
    matriz_corrida:np.ndarray =desplazamiento_canal(R,G,B,desplazamiento)
    imagen_filtro:Image.Image = Image.fromarray(np.array(matriz_corrida, dtype=np.uint8))
    mascara:str = "TP2_ReyMarino/mascaras/tv_mascara.png"
    instancia:str = "TP2_ReyMarino/mascaras/tv.png"
    return insertar_imagen.recorte_mascara(imagen_filtro, mascara, instancia)