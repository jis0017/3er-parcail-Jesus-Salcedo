import cv2
import face_recognition
import pyttsx3
import threading # Importamos threading para manejar la voz en un hilo separado y evitar bloqueos en el reconocimiento facial
import queue # Importamos queue para manejar una cola de mensajes de voz, 
#permitiendo que el hilo de voz procese un mensaje a la vez sin bloquear el reconocimiento facial


cola_voz = queue.Queue() # Cola para mensajes de voz, permite que el hilo de voz procese un mensaje a la vez sin bloquear el reconocimiento facial
motor_habla = pyttsx3.init()

voces = motor_habla.getProperty('voices')
if len(voces) > 2:
    motor_habla.setProperty('voice', voces[2].id)
motor_habla.setProperty('rate', 150) 

def servicio_voz():
    while True:
        mensaje = cola_voz.get()
        if mensaje is None: 
            break
        try:
            motor_habla.say(mensaje)
            motor_habla.runAndWait()
        except Exception as e:
            print(f"Error de voz: {e}")
        cola_voz.task_done()

hilo_dedicado = threading.Thread(target=servicio_voz, daemon=True)
hilo_dedicado.start()

def Hablarx_seguro(mensaje):
    cola_voz.put(mensaje)

caras_conocidas = []
lista_nombres = []  

persona1 = face_recognition.load_image_file('jennie.jpg')
persona2 = face_recognition.load_image_file('chuy.jpg')

encodings_p1 = face_recognition.face_encodings(persona1)
if encodings_p1:
    caras_conocidas.append(encodings_p1[0])
    lista_nombres.append('Jennie')

encodings_p2 = face_recognition.face_encodings(persona2)
if encodings_p2:
    caras_conocidas.append(encodings_p2[0])
    lista_nombres.append('el chuy')

camara = cv2.VideoCapture(0)
procesar_este_fotograma = True
ultimo_nombre_hablado = ""

while True:
    r, frame = camara.read()
    if not r:
        break
   
    if procesar_este_fotograma:
       
        small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
        rgb_small_frame = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)
        
        caras_encontradas = face_recognition.face_locations(rgb_small_frame)
        caras_codes = face_recognition.face_encodings(rgb_small_frame, caras_encontradas)
        
        nombres_en_pantalla = []
        for face_encoding in caras_codes:
            puntos = face_recognition.compare_faces(caras_conocidas, face_encoding)
            nombre_detectado = 'Sin Nombre'
            
            if True in puntos:
                primerpunto = puntos.index(True)
                nombre_detectado = lista_nombres[primerpunto] 
            
            nombres_en_pantalla.append(nombre_detectado)
            
           
            if nombre_detectado != ultimo_nombre_hablado and nombre_detectado != 'Sin Nombre':
                Hablarx_seguro(f'El nombre de la persona es {nombre_detectado}')
                print(f'El nombre de la persona es {nombre_detectado}')
                ultimo_nombre_hablado = nombre_detectado
                
        if not caras_codes:
            ultimo_nombre_hablado = ""

    procesar_este_fotograma = not procesar_este_fotograma

    
    for (arriba, derecha, abajo, izquierda), nombre in zip(caras_encontradas, nombres_en_pantalla):
        arriba *= 4; derecha *= 4; abajo *= 4; izquierda *= 4
        
        cv2.rectangle(frame, (izquierda, arriba), (derecha, abajo), (0, 255, 0), 2)
        cv2.putText(frame, nombre, (izquierda, arriba - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        
    cv2.imshow('frame', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
     
camara.release()
cv2.destroyAllWindows()