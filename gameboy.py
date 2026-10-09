from PIL import Image
import numpy as np

def calcular_brillos(R,G,B):
    BAYER_4 = [
    [ 0,  8,  2, 10],
    [12,  4, 14,  6],
    [ 3, 11,  1,  9],
    [15,  7, 13,  5],
    ]
    x = 1
    y = 1
    while (x != 160 and y != 144):
        brillo_pixel = (R[x,y] + G[x,y] + B[x,y])/3
        ajuste = (((BAYER_4*(y%4)*(x%4) + 0.5)/16)-0.5)*64
        brillo_pixel += ajuste

def filtro_gameboy(nombre_imagen):
    colores_gameboy = [(15, 56, 15), (48, 98, 48), (139, 172, 15), (155, 188, 15)]
    imagen_original = Image.open(nombre_imagen)
    imagen = imagen_original.resize(160,144).convert("RGB")
    matriz_colores = np.array(imagen)
    R = matriz_colores[:, :, 0]
    G = matriz_colores[:, :, 1]
    B = matriz_colores[:, :, 2]
    brillos = []

    
