"""
Create dataset from labeled image folders in data/.
Uses MediaPipe Tasks API (PoseLandmarker) for pose estimation.
Subfolders: away_from_body, correct, head_falling, poor_footwork
"""
import cv2
import numpy as np
import pandas as pd
import os
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ──── MediaPipe PoseLandmarker Setup ────
base_options = python.BaseOptions(
    model_asset_path=os.path.join(BASE_DIR, "pose_landmarker_heavy.task")
)
options = vision.PoseLandmarkerOptions(
    base_options=base_options,
    output_segmentation_masks=False,
    num_poses=1
)
detector = vision.PoseLandmarker.create_from_options(options)


def calculate_angle(a, b, c):
    """Calculate angle at point b given points a, b, c."""
    a, b, c = np.array(a), np.array(b), np.array(c)
    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(np.degrees(radians))
    if angle > 180:
        angle = 360 - angle
    return angle


def extract_features(image_path):
    """Extract biomechanical features from an image using MediaPipe PoseLandmarker."""
    try:
        mp_image = mp.Image.create_from_file(image_path)
    except Exception as e:
        print(f"  ❌ Cannot read: {os.path.basename(image_path)} ({e})")
        return None

    result = detector.detect(mp_image)

    if not result.pose_landmarks or len(result.pose_landmarks) == 0:
        print(f"  ⚠️ No pose detected: {os.path.basename(image_path)}")
        return None

    lm = result.pose_landmarks[0]  # First detected pose

    # Key landmark points (using normalized coordinates)
    nose = [lm[0].x, lm[0].y]
    left_shoulder = [lm[11].x, lm[11].y]
    right_shoulder = [lm[12].x, lm[12].y]
    left_elbow = [lm[13].x, lm[13].y]
    right_elbow = [lm[14].x, lm[14].y]
    left_wrist = [lm[15].x, lm[15].y]
    right_wrist = [lm[16].x, lm[16].y]
    left_hip = [lm[23].x, lm[23].y]
    right_hip = [lm[24].x, lm[24].y]
    left_knee = [lm[25].x, lm[25].y]
    right_knee = [lm[26].x, lm[26].y]
    left_ankle = [lm[27].x, lm[27].y]
    right_ankle = [lm[28].x, lm[28].y]

    # Normalization base
    shoulder_width = abs(left_shoulder[0] - right_shoulder[0])
    if shoulder_width < 0.01:
        return None

    # Feature 1: Head angle
    head_angle = calculate_angle(left_shoulder, nose, right_shoulder)

    # Feature 2: Foot distance (normalized)
    foot_distance = abs(left_ankle[0] - right_ankle[0]) / shoulder_width

    # Feature 3-4: Knee bend angles
    left_knee_angle = calculate_angle(left_hip, left_knee, left_ankle)
    right_knee_angle = calculate_angle(right_hip, right_knee, right_ankle)

    # Feature 5: Body tilt (normalized)
    body_tilt = abs(left_shoulder[1] - left_hip[1]) / shoulder_width

    # Feature 6-7: Elbow angles
    left_elbow_angle = calculate_angle(left_shoulder, left_elbow, left_wrist)
    right_elbow_angle = calculate_angle(right_shoulder, right_elbow, right_wrist)

    # Feature 8: Hip alignment
    hip_angle = abs(left_hip[0] - right_hip[0]) / shoulder_width

    # Feature 9: Weight distribution
    weight_distribution = abs(left_ankle[1] - right_ankle[1]) / shoulder_width

    return [
        head_angle,
        foot_distance,
        left_knee_angle,
        right_knee_angle,
        body_tilt,
        left_elbow_angle,
        right_elbow_angle,
        hip_angle,
        weight_distribution
    ]


FEATURE_COLUMNS = [
    "head_angle",
    "foot_distance",
    "left_knee_angle",
    "right_knee_angle",
    "body_tilt",
    "left_elbow_angle",
    "right_elbow_angle",
    "hip_angle",
    "weight_distribution",
    "label"
]


def main():
    data_dir = os.path.join(BASE_DIR, "data")

    if not os.path.isdir(data_dir):
        print(f"❌ Data directory not found: {data_dir}")
        return

    all_data = []

    for class_folder in sorted(os.listdir(data_dir)):
        class_path = os.path.join(data_dir, class_folder)
        if not os.path.isdir(class_path):
            continue

        label = class_folder
        print(f"\n📂 Processing class: {label}")
        count = 0

        for img_file in os.listdir(class_path):
            img_path = os.path.join(class_path, img_file)
            if not img_file.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp', '.webp')):
                continue

            features = extract_features(img_path)
            if features is not None:
                all_data.append(features + [label])
                count += 1

        print(f"  ✅ Extracted {count} samples for '{label}'")

    if not all_data:
        print("\n❌ No features were extracted. Check your images.")
        return

    df = pd.DataFrame(all_data, columns=FEATURE_COLUMNS)

    output_path = os.path.join(BASE_DIR, "dataset.csv")
    df.to_csv(output_path, index=False)

    print(f"\n{'='*50}")
    print(f"✅ Dataset created: {output_path}")
    print(f"   Total samples: {len(df)}")
    print(f"\n📊 Class distribution:")
    print(df["label"].value_counts().to_string())


if __name__ == "__main__":
    main()