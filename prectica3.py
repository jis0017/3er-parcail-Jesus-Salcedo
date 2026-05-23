import speech_recognition as sr
import pyttsx3
import pyjokes
import pywhatkit
import pyautogui
import os
import wikipedia
import datetime
import pywhatkit
import cv2
import easygui as vent
import json
import subprocess

def Hablarx(mensaje):
    hablar = pyttsx3.init()
    voces = hablar.getProperty('voices')
    hablar.setProperty('voice', voces[2].id)
    velocidad_voz = hablar.getProperty('rate')
    hablar.setProperty('rate', velocidad_voz - 500)
    hablar.say(mensaje)
    hablar.runAndWait()

escuchar = sr.Recognizer()


def escucharIA():
    while True:
        with sr.Microphone() as source:
            print("Escuchando...")
            audio = escuchar.listen(source, phrase_time_limit=5)
            try:
                print("Reconociendo...")
                text = escuchar.recognize_google(audio, language='es-US').lower()
                print(text)
                break
            except Exception as e:
                print("No te he entendido")
                Hablarx("Que lallos dijo ")
    return text
def HablarIA(texto):
    Hablarx(texto)

def decirchiste(comando):
    chiste = pyjokes.get_joke(language='es', category='all')
    Hablarx(chiste)

def buscarYoutube(comando):
    buscar = ''
    print("Buscando en youtube...")
    op = comando.find("youtube")
    buscar = comando[op + 8:]
    pywhatkit.playonyt(buscar)

def buscarGoogle(comando):
    #busquedas = ['buscar en google', 'googlea esto','encentra esto en google']
    buscar = ''
    print("Buscando en google...")
    op = comando.find("google")
    buscar = comando[op + 7:]
    pywhatkit.search(buscar)

def buscarWikipedia(comando):
    wikipedia.set_lang("es")
    op = comando.find("wikipedia")
    buscar = comando[op + 10:]
    resultado = wikipedia.summary(buscar, sentences=1)
    print(resultado)
    Hablarx(resultado)

numero = '+523345365748' # Asegúrate de incluir el código de país
mensaje = 'Hola, este es un mensaje programadon desde Python '
def enviarWhatsapp(numero, mensaje):
    try:
        pywhatkit.sendwhatmsg_instantly(
            numero,
            
            mensaje,
            wait_time=10,   # tiempo para que cargue WhatsApp Web
            tab_close=True  # cierra la pestaña después
        )
        print("Mensaje enviado correctamente")
        Hablarx("Mensaje enviado por WhatsApp")
    except Exception as e:
        print(f"Error: {e}")
        Hablarx("Hubo un error al enviar el mensaje")

def decirfecha():
    Hablarx("La fecha de hoy es...")
    fecha = datetime.datetime.now()
    Hablarx(fecha.strftime("%d de %B de %Y"))


def decirhora():
    Hablarx("La hora actual es...")
    hora = datetime.datetime.now()
    Hablarx(hora.strftime("%H:%M:%S"))
   
'''def capturarPantalla(comando):
    Hablarx("Capturando pantalla...")
    print("Capturando pantalla...")
    captura = pyautogui.screenshot()
    nombre ='C://Users/jdavi/OneDrive/Desktop/captura_pantalla.jpg'
    captura.save(nombre)
    img = cv2.imread(nombre)
    cv2.namedWindow("Pantalla", cv2.WINDOW_NORMAL)
    cv2.imshow("Pantalla", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()'''

def capturarPantalla(comando):
    Hablarx('Capturando pantalla...')
    print('Capturando pantalla...')
    captura = pyautogui.screenshot()
    archivo = vent.filesavebox(msg="Guardar Captura", title="Guardar Captura",
                                   default="captura_pantalla.jpg",filetypes=["*.jpg"])
    captura.save(archivo)
    
    img = cv2.imread(archivo)
    cv2.namedWindow("Pantalla", cv2.WINDOW_NORMAL)
    cv2.imshow("Pantalla", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def ComandosJson(comando):
    with open('comando.json','r',encoding='utf-8')as archivo:
        datos = json.load(archivo)
    if 'abre' in comando or 'abrir' in comando or 'chiste' in comando:
        for index in datos['abre']:
            if index in comando:
                programa = datos['abre'][index]
                subprocess.Popen(programa)
                break
        
        for index in datos['chiste']:
            if index in comando:
                chiste = datos['chiste'][index]
                Hablarx(chiste)
                break


Hablarx("Hola, soy tu minion, ¿en qué puedo ayudarte?")
    


while True:
    comando= None
    comando = escucharIA()
    HablarIA(comando)
    if "chiste" in comando:
        decirchiste(comando)
    if "youtube" in comando:
        buscarYoutube(comando)
        break
    if "google" in comando:
        buscarGoogle(comando)
        break
    if 'wikipedia' in comando:
        buscarWikipedia(comando)
        break
    if 'la fecha' in comando:
        decirfecha()
        break
    if 'la hora' in comando:
        decirhora()
        break
    if 'enviar whatsapp' in comando:
        enviarWhatsapp(numero, mensaje)
        break
    if 'pantalla' in comando:
        capturarPantalla(comando)
        break
    if 'abrir' in comando or 'abre' in comando or 'chiste' in comando:
        ComandosJson(comando)
    if 'Salir' in comando:
        Hablarx("Adios, hasta luego")
    break
    