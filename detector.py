from ultralytics import YOLO
import cv2
import os

# Load model once (for efficiency)
MODEL_PATH = os.path.join("models", "best.pt")
model = YOLO(MODEL_PATH)

def detect_objects(file_path, conf_thres=0.25):
    """
    Run YOLOv8 detection on an image/video.
    
    Args:
        file_path (str): Path to input image/video
        conf_thres (float): Confidence threshold
    
    Returns:
        detections (list): List of detections (class, confidence, bbox)
        output_path (str): Path to annotated image/video
    """
    results = model.predict(source=file_path, save=True, conf=conf_thres, project="runs/streamlit", name="preds")

    detections = []
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            xyxy = box.xyxy[0].tolist()
            class_name = model.names[cls]
            detections.append({
                "class": class_name,
                "confidence": conf,
                "bbox": xyxy
            })

    # YOLO saves annotated results automatically
    output_path = results[0].save_dir
    # Find the first saved file (image/video)
    annotated_files = [os.path.join(output_path, f) for f in os.listdir(output_path)]
    annotated_files = [f for f in annotated_files if f.endswith((".jpg", ".png", ".mp4"))]
    if annotated_files:
        output_file = annotated_files[0]
    else:
        output_file = None

    return detections, output_file
