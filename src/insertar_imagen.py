from PIL import Image

def crear_imagen(imagen:Image, mascara:Image, instancia:Image, w:int, h:int, x0:int, y0:int)->Image.Image:
    final = Image.new("RGB", (w,h))
    for y in range(h):
        for x in range(w):
            if mascara.getpixel((x,y)) > 130: #130 en vez de 255 por si cambia tono por compresion
                pixel:tuple = imagen.getpixel((x - x0,y - y0))
            else:
                pixel:tuple = instancia.getpixel((x,y))
            final.putpixel((x,y), pixel)
    return final

def encontrar_esquina(mascara:Image, w:int, h:int)->tuple:
    x0:int = w
    y0:int = h
    x1:int = 0
    y1:int = 0
    for y in range(h):
        for x in range(w):
            if mascara.getpixel((x,y)) > 130: #130 en vez de 255 por si cambia tono por compresion
                x0:int = min(x0, x)
                x1:int = max(x1, x)
                y0:int = min(y0, y)
                y1:int = max(y1, y)

    return (x0,y0) , (x1, y1)

def recorte_mascara(imagen:Image.Image, mascara:str, instancia:str)->Image.Image:
    img_mascara:Image.Image = Image.open(mascara).convert("L")
    img_instancia:Image.Image = Image.open(instancia).convert("RGB")
    w_mascara, h_mascara = img_mascara.size
    (x0, y0) , (x1, y1)= encontrar_esquina(img_mascara, w_mascara, h_mascara)
    width:int = x1 - x0 + 1
    height:int = y1 - y0 + 1
    imagen:Image.Image = imagen.resize((width, height))
    return crear_imagen(imagen, img_mascara, img_instancia, w_mascara, h_mascara, x0, y0)


