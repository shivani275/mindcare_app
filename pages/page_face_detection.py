import numpy as np
from PIL import Image

# Optional imports
try:
    import cv2
except ImportError:
    cv2 = None

try:
    from fer import FER
except ImportError:
    FER = None

# Initialize detectors once (for speed)
FER_DETECTOR = FER(mtcnn=True) if FER else None
FACE_CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml") if cv2 else None
SMILE_CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_smile.xml") if cv2 else None


def detect_faces_with_fer(pil_image):
    """
    Detect faces and emotions using the FER library.
    Returns a list of dicts: {box: (x,y,w,h), emotion: str, scores: dict}
    """
    results = []
    if FER_DETECTOR is None:
        return results

    img = np.array(pil_image.convert("RGB"))
    try:
        detections = FER_DETECTOR.detect_emotions(img)
    except Exception:
        return results

    for det in detections:
        box = det.get("box")
        emotions = det.get("emotions", {})
        top_emotion = max(emotions, key=emotions.get) if emotions else "unknown"
        if box:
            results.append({
                "box": tuple(box),
                "emotion": top_emotion,
                "scores": emotions
            })
    return results


def detect_faces_and_smile_opencv(pil_image):
    """
    Detect faces using OpenCV Haar cascades and classify as happy/neutral based on smiles.
    Returns a list of dicts: {box: (x,y,w,h), emotion: str, scores: dict}
    """
    results = []
    if cv2 is None or FACE_CASCADE is None or SMILE_CASCADE is None:
        return results

    try:
        img = np.array(pil_image.convert("RGB"))
        bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    except Exception:
        return results

    faces = FACE_CASCADE.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        smiles = SMILE_CASCADE.detectMultiScale(roi_gray, scaleFactor=1.7, minNeighbors=20)
        emotion = "happy" if len(smiles) > 0 else "neutral"
        results.append({
            "box": (x, y, w, h),
            "emotion": emotion,
            "scores": {}  # keep format consistent with FER
        })
    return results
