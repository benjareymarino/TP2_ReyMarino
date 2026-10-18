from PIL import Image
import numpy as np
from src import insertar_imagen

def despl_canal(R:np.ndarray,G:np.ndarray,B:np.ndarray, desplazamiento:int)->np.ndarray:
    nueva_matriz:list = []
    for y in range(240):
        fila:list = []
        for x in range(320):
            red = R[y,x]
            green = G[y,x]
            blue = B[y,x]
            if x - desplazamiento >= 0:
                red = R[y, x- desplazamiento]
            if x + desplazamiento < 320:
                blue = B[y, x + desplazamiento]
            if (y%2) == 0:
                red = red//2
                green = green//2
                blue = blue//2
            fila.append([red,green,blue])
        nueva_matriz.append(fila)
    return np.array(nueva_matriz, dtype = np.uint8)


def filtro_crt(nombre_imagen:str, desplazamiento:int)->np.ndarray:
    imagen_original:Image = Image.open(nombre_imagen)
    imagen = imagen_original.resize((320,240)).convert("RGB")
    matriz_colores = np.array(imagen).astype(np.int32)
    R = matriz_colores[:, :, 0]
    G = matriz_colores[:, :, 1]
    B = matriz_colores[:, :, 2]
    ya_corrido:np.ndarray =despl_canal(R,G,B,desplazamiento)
    imagen_filtro:Image = Image.fromarray(np.array(ya_corrido, dtype=np.uint8))
    mascara = "TP2_ReyMarino/materiales/tv_mascara.png"
    instancia = "TP2_ReyMarino/materiales/tv.png"
    return insertar_imagen.recorte_mascara(imagen_filtro, mascara, instancia)
'''
imagen = "TP2_ReyMarino/materiales/statue_of_liberty.png"
filtro = filtro_crt(imagen, 3)
filtro.show()
'''