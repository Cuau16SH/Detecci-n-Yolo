import cv2
from ultralytics import YOLO

# Cargar el modelo personalizado que acabas de entrenar
model = YOLO("ruta de tu modelo entrenado, por ejemplo: runs/detect/train/weights/best.pt")

# Abrir la cámara web (0 es la cámara predeterminada)
cap = cv2.VideoCapture(0)

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    # Ejecutar inferencia sobre el cuadro actual de la cámara
    results = model(frame, stream=True)

    # Renderizar detecciones sobre la imagen
    for r in results:
        annotated_frame = r.plot()

    # Mostrar la ventana en vivo
    cv2.imshow("Deteccion en vivo con YOLO11", annotated_frame)

    # Presiona 'q' para salir
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()