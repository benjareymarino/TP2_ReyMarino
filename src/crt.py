from PIL import Image
import numpy as np
from src import insertar_imagen

def desplazamiento_canal(R:np.ndarray,G:np.ndarray,B:np.ndarray, desplazamiento:int)->np.ndarray:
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


def filtro_crt(nombre_imagen:str, desplazamiento:int)->Image.Image:
    imagen_original:Image.Image = Image.open(nombre_imagen)
    imagen = imagen_original.resize((320,240)).convert("RGB")
    matriz_colores = np.array(imagen).astype(np.int32)
    R:np.ndarray = matriz_colores[:, :, 0]
    G:np.ndarray = matriz_colores[:, :, 1]
    B:np.ndarray = matriz_colores[:, :, 2]
    matriz_corrida:np.ndarray =desplazamiento_canal(R,G,B,desplazamiento)
    imagen_filtro:Image.Image = Image.fromarray(np.array(matriz_corrida, dtype=np.uint8))
    mascara:str = "TP2_ReyMarino/materiales/tv_mascara.png"
    instancia:str = "TP2_ReyMarino/materiales/tv.png"
    return insertar_imagen.recorte_mascara(imagen_filtro, mascara, instancia)