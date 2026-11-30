import cv2
import pytesseract
import re
import pandas as pd
from matplotlib import pyplot as plt
from pathlib import Path

# Esta función sirve para guardar el texto de la imagen de apollo 11 por columunas
# Dimensiones de la imagen 1571 x 1196

def recortar_imagen_apolo(img):

    #CABECERA (FLIGHT PLAN)

    imageOut = img[140:195, 550:950]
    imageOut = cv2.resize(imageOut, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    _, imageOut = cv2.threshold(imageOut, 127, 255, cv2.THRESH_BINARY)

    config = "--psm 7"
    texto = pytesseract.image_to_string(imageOut, config=config)

    cabecera = " ".join(texto.split())


    # COLUMNA 1 (TIME)

    imageOut = img[200:1090, 50:270]
    imageOut = cv2.resize(imageOut, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    _, imageOut = cv2.threshold(imageOut, 127, 255, cv2.THRESH_BINARY)

    # La variable config sirve para configurar parámetros personalizados para seleccionar el texto de la imagen
    # En este caso --psm 6 sirve para indicar coger la información como un bloque uniforme de texto, es ideal para crear columnas

    config = "--psm 6"
    texto = pytesseract.image_to_string(imageOut, config=config)

    columna_1 = texto.replace("- ", "")


    # COLUMNA 2 (EVENT)

    imageOut = img[200:1090, 270:800]
    imageOut = cv2.resize(imageOut, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    _, imageOut = cv2.threshold(imageOut, 127, 255, cv2.THRESH_BINARY)

    texto = pytesseract.image_to_string(imageOut, config=config)

    texto_limpio = " ".join(texto.split())

    # Expresión regular para coger exactamente la información de la columna EVENT
    patron = r"(?:EVENT\b|(?:[A-Z]{2,4}:\s*)+|MAX Q\b).*?(?=\s+(?:[A-Z]{2,4}:|MAX Q\b)|$)"

    columna_2 = re.findall(patron, texto_limpio)


    # COLUMNA 3 (REMARKS)

    imageOut = img[200:1090, 900:]
    imageOut = cv2.resize(imageOut, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    _, imageOut = cv2.threshold(imageOut, 127, 255, cv2.THRESH_BINARY)

    config = "--psm 4"

    texto = pytesseract.image_to_string(imageOut, config=config)

    patron = r"(?:\r?\n\s*){2,}|\r?\n(?=(?:ALTITUDE|PROP DUMP)\b)"

    columna_3 = re.split(patron, texto.strip())


    # PIE DE TABLA

    recortes_pie = [
        img[1094:1129, 125:430],    # MISSON G
        img[1094:1129, 440:810],    # EDITION FINAL
        img[1094:1129, 822:1210],   # DATE JULY 1, 1969
        img[1094:1129, 1220:1400],  # PAGE 3-i
    ]

    pie_campos = []
    
    for recorte in recortes_pie:
        imageOut = cv2.resize(recorte, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
        _, imageOut = cv2.threshold(imageOut, 127, 255, cv2.THRESH_BINARY)
        texto = pytesseract.image_to_string(imageOut, config="--psm 7")
        pie_campos.append(" ".join(texto.split()))


    # Reemplazar la letra "j" por "i" en el campo PAGE 3-i

    pie_campos[3] = pie_campos[3].replace("j", "i")


    # SUBPIE DE TABLA

    imageOut = img[1137:1168, 120:380]
    imageOut = cv2.resize(imageOut, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    _, imageOut = cv2.threshold(imageOut, 127, 255, cv2.THRESH_BINARY)

    texto = pytesseract.image_to_string(imageOut, config=config)

    subpie = " ".join(texto.split())

    # Creación de un DataFrame con los datos extraídos

    datos = {
        columna_1.split()[0]: pd.Series(columna_1.split()[1:]),
        columna_2[0]: pd.Series(columna_2[1:]),
        columna_3[0]: ""
    }

    df = pd.DataFrame(datos)

    df.loc[0, columna_3[0]] = columna_3[1]
    df.loc[6, columna_3[0]] = columna_3[2]
    df.loc[7, columna_3[0]] = columna_3[3]
    df.loc[9, columna_3[0]] = columna_3[4]

    # Repartir el pie de la tabla entre las 3 columnas del DataFrame
    df.loc[len(df)] = [
        pie_campos[0],
        f"{pie_campos[1]} | {pie_campos[2]}",
        pie_campos[3],
    ]

    # Añadir el subpie debajo del pie de la tabla
    df.loc[len(df)] = [subpie, "", ""]

    # Insertar la cabecera arriba del todo (encima de TIME, EVENT y REMARKS)
    fila_cabecera = pd.DataFrame([["", cabecera, ""]], columns=df.columns)
    fila_titulos = pd.DataFrame([list(df.columns)], columns=df.columns)

    df = pd.concat([fila_cabecera, fila_titulos, df], ignore_index=True)

    df.to_csv("Documento_apollo11.csv", index=False, header=False)



def imagen_a_texto(ruta):

    #Añado setattr para que vscode no me produzca un error por pytesseract
    setattr(pytesseract.pytesseract, "tesseract_cmd", r"C:\Program Files\Tesseract-OCR\tesseract.exe")
    
    img = cv2.imread(str(ruta))

    if img is None:

        print(f"Error: No se ha podido cargar la imagen. Comprueba que la ruta es correcta: {ruta}")
        return

    else:
        
        recortar_imagen_apolo(img)
        


ruta_imagen = Path(__file__).parent / "apollo 11 ascent timeline.webp"
resultado = imagen_a_texto(ruta_imagen)