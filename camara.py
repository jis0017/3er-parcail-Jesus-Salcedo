import cv2

cam = cv2.VideoCapture(0)

if not cam.isOpened():
    print("No se abrió la cámara")
    exit()

while True:

    ret, frame = cam.read()

    if not ret:
        print("No se pudo leer")
        break

    cv2.imshow("Camara", frame)

    tecla = cv2.waitKey(1)

    if tecla == 27:
        break

cam.release()
cv2.destroyAllWindows()