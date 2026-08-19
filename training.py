from ultralytics import YOLO

if __name__ == '__main__':
    # 1. Cargar el modelo base YOLO11
    model = YOLO("yolo11n.pt")

    # 2. Iniciar el entrenamiento
    # Reemplaza la ruta 'ruta/a/data.yaml' por la ubicación real de tu data.yaml
    results = model.train(
        data="C:\\Users\\cuauh\\OneDrive\\Documents\\Uni\\7mo\\My-First-Project-2\\data.yaml",
        epochs=50,
        patience=10,
        imgsz=640,
 # Aumentación de datos al vuelo (Data Augmentation)
        degrees=10.0,          # Rotaciones aleatorias de +-10 grados
        scale=0.5,             # Escalado aleatorio
        mosaic=1.0,            # Entrenamiento en mosaico
        mixup=0.1,              # Mezcla de imágenes para mejor generalización
        
        device=0,
        workers=0
    )

    