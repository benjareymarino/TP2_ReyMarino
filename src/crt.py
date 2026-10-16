from PIL import Image
import numpy as np
import math

def despl_canal(R:np.ndarray,G:np.ndarray,B:np.ndarray, desplazamiento:int)->np.ndarray:
    nueva_matriz:list = []
    
    return

def filtro_crt(nombre_imagen:str, desplazamiento=3)->np.ndarray:
    imagen_original = Image.open(nombre_imagen)
    imagen = imagen_original.resize((320,240)).convert("RGB")
    matriz_colores = np.array(imagen).astype(np.int32)
    R = matriz_colores[:, :, 0]
    G = matriz_colores[:, :, 1]
    B = matriz_colores[:, :, 2]
    ya_corrido:np.ndarray =despl_canal(R,G,B,desplazamiento)