import easyocr
lenguaje = easyocr.Reader(['es']) #Seleccionamos el idioma español
resultado = lenguaje.readtext('refran.png') #Leemos el texto de la imagen
for (p1 , texto , p2) in resultado: #Recorremos el resultado y mostramos el texto
    print(texto) #Imprimimos el texto obtenido