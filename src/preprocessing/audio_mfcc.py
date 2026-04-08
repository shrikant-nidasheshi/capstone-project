import os
import librosa
import numpy as np

AUDIO_DIR = "../../data/processed/audio"
OUTPUT_DIR = "../../data/processed/mfcc"

os.makedirs(OUTPUT_DIR, exist_ok=True)

MAX_FILES = 10
processed = 0

print("📊 MFCC extraction (TEST MODE: 10 files)\n")

for file in os.listdir(AUDIO_DIR):

    if not file.endswith(".wav"):
        continue

    if processed >= MAX_FILES:
        break

    audio_path = os.path.join(AUDIO_DIR, file)
    y, sr = librosa.load(audio_path, sr=16000)

    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=40)

    np.save(
        os.path.join(OUTPUT_DIR, file.replace(".wav", ".npy")),
        mfcc
    )

    processed += 1
    print(f"✅ ({processed}/10) MFCC for {file}")

print("\n🎉 MFCC test preprocessing completed.")
