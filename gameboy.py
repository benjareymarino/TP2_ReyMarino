from PIL import Image
import numpy as np

def filtro_gameboy(imagen_original):
    colores_gameboy = [(15, 56, 15), (48, 98, 48), (139, 172, 15), (155, 188, 15)]
    imagen = imagen_original.resize(160,144)
    
