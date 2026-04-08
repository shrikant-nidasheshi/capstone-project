import os
import cv2

VIDEO_DIR = "../../data/raw/crema_d/video"
OUTPUT_DIR = "../../data/processed/video_frames"

os.makedirs(OUTPUT_DIR, exist_ok=True)

MAX_FILES = 10
processed = 0
FRAME_RATE = 5

print("🎥 Video frame extraction (TEST MODE: 10 files)\n")

for file in os.listdir(VIDEO_DIR):

    if not file.endswith(".flv"):
        continue

    if processed >= MAX_FILES:
        break

    video_path = os.path.join(VIDEO_DIR, file)
    video_id = file.replace(".flv", "")
    save_dir = os.path.join(OUTPUT_DIR, video_id)

    os.makedirs(save_dir, exist_ok=True)

    cap = cv2.VideoCapture(video_path)
    fps = int(cap.get(cv2.CAP_PROP_FPS))
    interval = max(1, fps // FRAME_RATE)

    frame_count = 0
    saved = 0

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        if frame_count % interval == 0:
            cv2.imwrite(
                os.path.join(save_dir, f"frame_{saved}.jpg"),
                frame
            )
            saved += 1

        frame_count += 1

    cap.release()
    processed += 1
    print(f"✅ ({processed}/10) Frames from {video_id}")

print("\n🎉 Video test preprocessing completed.")
