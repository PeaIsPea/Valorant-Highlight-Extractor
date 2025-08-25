import cv2
from ultralytics import YOLO

def detect_kills(video_path, model_path, conf=0.5):
    model = YOLO(model_path)

    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    timestamps = []
    frame_id = 0
    kill_active = False

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        results = model.predict(frame, conf=conf, verbose=False)

        if len(results[0].boxes) > 0:
            if not kill_active:
                timestamp = frame_id / fps
                timestamps.append(timestamp)
                kill_active = True
        else:
            kill_active = False

        frame_id += 1

    cap.release()
    return timestamps
