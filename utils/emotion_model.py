# file: utils/emotion_model.py

import numpy as np
from PIL import Image

# -------------------------------
# Try importing dependencies
# -------------------------------
try:
    import cv2
except ImportError:
    cv2 = None

try:
    from fer import FER
except ImportError:
    FER = None

# -------------------------------
# FER-based Emotion Detection
# -------------------------------
def detect_faces_with_fer(pil_image):
    """Detect faces & emotions using FER library."""
    results = []
    if FER is None:
        return results

    img = np.array(pil_image)
    detector = FER(mtcnn=True)
    try:
        detections = detector.detect_emotions(img)
    except Exception:
        return results

    for det in detections:
        box = det.get("box")
        emotions = det.get("emotions", {})
        top_emotion = max(emotions, key=emotions.get) if emotions else "unknown"
        results.append({
            "box": box,
            "emotion": top_emotion,
            "scores": emotions
        })

    return results

# -------------------------------
# OpenCV-based Smile Detection
# -------------------------------
def detect_faces_and_smile_opencv(pil_image):
    """Detect faces & smiles using OpenCV Haar cascades."""
    results = []
    if cv2 is None:
        return results

    try:
        img = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    except Exception:
        return results

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    smile_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_smile.xml"
    )

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))

    for (x, y, w, h) in faces:
        roi = gray[y:y+h, x:x+w]
        smiles = smile_cascade.detectMultiScale(roi, scaleFactor=1.7, minNeighbors=20)
        emotion = "happy" if len(smiles) > 0 else "neutral"
        results.append({
            "box": (x, y, w, h),
            "emotion": emotion
        })

    return results

# -------------------------------
# Unified Wrapper
# -------------------------------
def emotion_model(pil_image, method="fer"):
    """
    Wrapper function to detect emotions.
    method = "fer" (default) or "opencv"
    """
    if method == "fer":
        return detect_faces_with_fer(pil_image)
    elif method == "opencv":
        return detect_faces_and_smile_opencv(pil_image)
    else:
        return []
