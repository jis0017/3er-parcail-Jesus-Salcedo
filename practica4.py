import speech_recognition as sr
import pyttsx3
import cv2
import pyjokes
from openai import OpenAI

def Hablarx(mensaje):
    hablar = pyttsx3.init()
    voces = hablar.getProperty('voices')
    hablar.setProperty('voice', voces[0].id)
    velocidad_voz = hablar.getProperty('rate')
    hablar.setProperty('rate', velocidad_voz -550)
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

client = OpenAI(api_key="", base_url="https://api.gemini.com/v1")

def buscarIA(comando):
    respusta = client.chat.completions.create(
        model = 'gemini-1.5-pro',
        messages = [
            {'role': 'user', 'content': comando}
        ]
    )
    return respusta.choices[0].message.content

client1 = OpenAI(
    api_key= 'sk-f5c8ba2134e646a08110899178ba8a03',
    base_url= 'https://api.deepseek.com'
)


def buscarDeepseek(comando):
    respusta = client1.chat.completions.create(
        model = 'gemini-1.5-pro',
        messages = [
            {'role': 'user', 'content': comando}
        ]
    )
    return respusta.choices[0].message.content

while True:
    comando= None
    comando = escucharIA()
    HablarIA(comando)
    if "bienestar" in comando:
        Hablarx("Hola, soy tu IA del Bienestar, ¿en qué puedo ayudarte?")
        while True:
            print('Segundo ciclo')
            comando = None
            comando = escucharIA()
            if "chiste" in comando:
                decirchiste(comando)
                break
            if 'buscar' in comando or 'busca' in comando or 'buscame' in comando or 'investiga' in comando:
                respuesta = buscarIA(comando)
                Hablarx(respuesta)
            else:
                respusta = buscarIA(comando)
                Hablarx(respusta)
                break
    break