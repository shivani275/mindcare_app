# file: pages/page_emotion.py
import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import numpy as np
import cv2

try:
    from fer import FER
except ImportError:
    FER = None

# Optional: MoviePy for video/audio processing
try:
    from moviepy.editor import VideoFileClip
    MOVIEPY_AVAILABLE = True
except ImportError:
    MOVIEPY_AVAILABLE = False


# ------------------------
# Helper Functions
# ------------------------

def detect_faces_with_fer(pil_image):
    """Detect faces and emotions using FER."""
    if FER is None:
        return []

    image = np.array(pil_image)
    if image.shape[2] == 3:  # Convert RGB to BGR
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    detector = FER(mtcnn=True)
    try:
        detections = detector.detect_emotions(image)
    except Exception:
        return []

    results = []
    for det in detections:
        box = det.get("box")
        emotions = det.get("emotions", {})
        top_emotion = max(emotions, key=emotions.get) if emotions else "unknown"
        if box:
            results.append({"box": box, "emotion": top_emotion, "scores": emotions})
    return results


def detect_faces_and_smile_opencv(pil_image):
    """Fallback using OpenCV Haar cascades (no emotions)."""
    if cv2 is None:
        return []

    image = np.array(pil_image)
    gray = cv2.cvtColor(image, cv2.COLOR_RGB2GRAY)

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    smile_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_smile.xml"
    )

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60))
    results = []

    for (x, y, w, h) in faces:
        roi_gray = gray[y:y+h, x:x+w]
        smiles = smile_cascade.detectMultiScale(roi_gray, scaleFactor=1.7, minNeighbors=20)
        emotion = "happy" if len(smiles) > 0 else "neutral"
        results.append({"box": (x, y, w, h), "emotion": emotion, "scores": {}})
    return results


def draw_faces_with_emotions(image, detections):
    """Draw bounding boxes and emotion labels on image."""
    img_draw = image.copy()
    draw = ImageDraw.Draw(img_draw)
    font = ImageFont.load_default()

    for d in detections:
        x, y, w, h = d["box"]
        draw.rectangle([x, y, x + w, y + h], outline="red", width=3)
        draw.text((x, max(y - 15, 0)), d["emotion"], fill="red", font=font)

    return img_draw


# ------------------------
# Main Page
# ------------------------

def show(navigate):
    st.title("😃 Emotion & Face Detection")

    tab_video, tab_image = st.tabs(["📹 Video Detection", "📸 Image Detection"])

    # ---------------- VIDEO TAB ----------------
    with tab_video:
        st.subheader("Upload a video for emotion & audio analysis")
        uploaded_file = st.file_uploader("Upload a video", type=["mp4", "mov", "avi"])
        if uploaded_file:
            with open("temp_video.mp4", "wb") as f:
                f.write(uploaded_file.read())

            st.video("temp_video.mp4")

            if MOVIEPY_AVAILABLE:
                try:
                    clip = VideoFileClip("temp_video.mp4")
                    st.write(f"⏱ Duration: {clip.duration:.2f} seconds")

                    if clip.audio:
                        clip.audio.write_audiofile("temp_audio.wav")
                        st.audio("temp_audio.wav")
                    else:
                        st.warning("No audio track found in this video.")
                except Exception as e:
                    st.error(f"⚠️ Error processing video: {e}")
            else:
                st.info("MoviePy not installed. Showing video only.")

    # ---------------- IMAGE TAB ----------------
    with tab_image:
        st.subheader("Capture or upload an image")
        img_file = st.camera_input("Take a selfie")
        uploaded = st.file_uploader("Or upload an image", type=["png", "jpg", "jpeg"])

        image = None
        if img_file:
            image = Image.open(img_file).convert("RGB")
        elif uploaded:
            image = Image.open(uploaded).convert("RGB")

        if image:
            # Display input image
            st.image(image, caption="Input Image", width=300)

            # Run detection
            with st.spinner("Analyzing emotions..."):
                detections = detect_faces_with_fer(image)
                if not detections:
                    detections = detect_faces_and_smile_opencv(image)

            if not detections:
                st.error("❌ No faces detected.")
            else:
                st.success(f"✅ {len(detections)} face(s) detected.")
                img_draw = draw_faces_with_emotions(image, detections)
                st.image(img_draw, caption="Detected Faces & Emotions", use_column_width=True)

    # ---------------- BACK BUTTON ----------------
    if st.button("← Back"):
        navigate("home")
        st.stop()
