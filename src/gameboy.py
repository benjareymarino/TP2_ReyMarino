from PIL import Image
import numpy as np, math
from src import insertar_imagen

def rgb_a_verdes(R:np.ndarray,G:np.ndarray,B:np.ndarray)->np.ndarray:
    colores_gameboy:list = [(15, 56, 15), (48, 98, 48), (139, 172, 15), (155, 188, 15)]
    nueva_matriz:list = []
    BAYER_4:list = [
    [ 0,  8,  2, 10],
    [12,  4, 14,  6],
    [ 3, 11,  1,  9],
    [15,  7, 13,  5],
    ]
    for y in range(144):
        fila:list = []
        for x in range(160):
            brillo_pixel:float = (R[y,x] + G[y,x] + B[y,x])/3
            ajuste:float = (((BAYER_4[y%4][x%4] + 0.5)/16)-0.5)*64
            brillo_pixel += ajuste
            indice:int = max(0, min(3, math.floor(brillo_pixel/64)))
            fila.append(colores_gameboy[indice])
        nueva_matriz.append(fila)
    return np.array(nueva_matriz, dtype = np.uint8)

def filtro_gameboy(nombre_imagen:str)->Image.Image:
    imagen_original:Image.Image = Image.open(nombre_imagen)
    imagen = imagen_original.resize((160,144)).convert("RGB")
    matriz_colores = np.array(imagen).astype(np.int32)
    R = matriz_colores[:, :, 0]
    G = matriz_colores[:, :, 1]
    B = matriz_colores[:, :, 2]
    matriz_gameboy:np.ndarray = rgb_a_verdes(R, G, B)
    imagen_filtro:Image = Image.fromarray(matriz_gameboy)
    mascara:str = "TP2_ReyMarino/materiales/gameboy_mascara.png"
    instancia:str = "TP2_ReyMarino/materiales/gameboy.png"
    return insertar_imagen.recorte_mascara(imagen_filtro, mascara, instancia)