import cv2
import face_recognition
import pyttsx3

def Hablarx(mensaje):
    hablar = pyttsx3.init()
    voces = hablar.getProperty('voices')
    hablar.setProperty('voice', voces[2].id)
    velocidad_voz = hablar.getProperty('rate')
    hablar.setProperty('rate', velocidad_voz - 500)
    hablar.say(mensaje)
    hablar.runAndWait()


caras = []
nombre = []

persona1 = face_recognition.load_image_file('jennie.jpg')
persona2 = face_recognition.load_image_file('chuy.jpg')


if face_recognition.face_encodings(persona1):
    persona1encontrda = face_recognition.face_encodings(persona1)[0]
    caras.append(persona1encontrda)
    nombre.append('Jennie')

if face_recognition.face_encodings(persona2):
    persona2encontrda = face_recognition.face_encodings(persona2)[0]
    caras.append(persona2encontrda)
    nombre.append(' el -chuy')



camara = cv2.VideoCapture(0)
while True:
    r, frame = camara.read()
    if not r:
        break
    caras_encontradas = face_recognition.face_locations(frame)
    caras_codes = face_recognition.face_encodings(frame, caras_encontradas)
    for (arriba , derecha , abajo , izquierda) , caras_codes in zip(caras_encontradas, caras_codes):
        puntos = face_recognition.compare_faces(caras, caras_codes)
        nombre = 'Sin Nombre'
        if True in puntos:
            primerpunto = puntos.index(True)
            nombre = nombre[primerpunto]
        cv2.rectangle(frame, (izquierda, arriba), (derecha, abajo), (0, 255, 0), 2)
        Hablarx(f'El nombre de la persona es {nombre}')
        print(f'El nombre de la persona es {nombre}')
        
    cv2.imshow('frame', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
     
camara.release()
cv2.destroyAllWindows()

