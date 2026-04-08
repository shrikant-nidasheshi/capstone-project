import os
import subprocess
import pandas as pd

VIDEO_DIR = "../../data/raw/crema_d/video"
LABELS_FILE = "../../data/metadata/labels.csv"
OUTPUT_AUDIO_DIR = "../../data/processed/audio"

os.makedirs(OUTPUT_AUDIO_DIR, exist_ok=True)

df = pd.read_csv(LABELS_FILE)

MAX_FILES = 10
# MAX_FILES = len(df)
processed = 0

print("🔊 Audio extraction (TEST MODE: 10 files)\n")

for _, row in df.iterrows():
    #commeting this if condistion
    if processed >= MAX_FILES:
        break

    video_name = row["filename"]
    video_path = os.path.join(VIDEO_DIR, video_name)

    if not os.path.exists(video_path):
        continue

    audio_name = video_name.replace(".flv", ".wav")
    audio_path = os.path.join(OUTPUT_AUDIO_DIR, audio_name)

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i", video_path,
            "-vn",
            "-acodec", "pcm_s16le",
            "-ar", "16000",
            "-ac", "1",
            audio_path
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if os.path.exists(audio_path):
        processed += 1
        print(f"✅ ({processed}/10) {audio_name}")

print("\n🎉 Audio test preprocessing completed.")
