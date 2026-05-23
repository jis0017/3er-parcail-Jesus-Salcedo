import cv2
import pytesseract
import pyttsx3
voz = pyttsx3.init()
voces = voz.getProperty('voices')
voz.setProperty('rate', 160)
voz.setProperty('volume', 2)
voz.setProperty('voice', voces[2].id)


pytesseract.pytesseract.tesseract_cmd= r"C:\Program Files\Tesseract-OCR\tesseract.exe"

texto = cv2.imread("poema.jpg")
gris = cv2.cvtColor(texto, cv2.COLOR_BGR2GRAY)
salida = pytesseract.image_to_string(gris)
print(salida)
voz.say(salida)
voz.runAndWait()