import os
import csv

# ---------------- PATHS ----------------
VIDEO_DIR = "../../data/raw/crema_d/video"
OUTPUT_DIR = "../../data/metadata"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "labels.csv")

# ---------------- EMOTION MAP ----------------
EMOTION_MAP = {
    "ANG": "Angry",
    "HAP": "Happy",
    "SAD": "Sad",
    "FEA": "Fear",
    "DIS": "Disgust",
    "NEU": "Neutral"
}

# ---------------- CREATE OUTPUT DIR ----------------
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ---------------- PARSING ----------------
print("Starting label parsing...\n")

with open(OUTPUT_FILE, mode="w", newline="") as csv_file:
    writer = csv.writer(csv_file)
    writer.writerow([
        "filename",
        "speaker_id",
        "emotion_code",
        "emotion",
        "intensity"
    ])

    total_files = 0

    for file in os.listdir(VIDEO_DIR):

        if not file.endswith(".flv"):
            continue

        parts = file.replace(".flv", "").split("_")

        # Safety check
        if len(parts) < 4:
            continue

        speaker_id = parts[0]
        emotion_code = parts[2]
        intensity = parts[3]

        emotion = EMOTION_MAP.get(emotion_code, "Unknown")

        writer.writerow([
            file,
            speaker_id,
            emotion_code,
            emotion,
            intensity
        ])

        total_files += 1

print(f"✅ Parsing completed successfully!")
print(f"📄 Total files parsed: {total_files}")
print(f"📁 Output saved at: data/metadata/labels.csv")
