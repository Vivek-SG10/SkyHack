"""
Flask API for Cricket Batsman Stance Analysis.
Uses MediaPipe Tasks API (PoseLandmarker) for pose estimation.
Serves the frontend and provides /api/analyze endpoint.
"""
import os
import cv2
import base64
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import joblib
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder="static", static_url_path="")

# ──────────── Paths ────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ──────────── Load ML Components ────────────
model = None
scaler = None
label_encoder = None

def load_ml_models():
    global model, scaler, label_encoder
    model_path = os.path.join(BASE_DIR, "model.pkl")
    scaler_path = os.path.join(BASE_DIR, "scaler.pkl")
    le_path = os.path.join(BASE_DIR, "label_encoder.pkl")
    if os.path.exists(model_path) and os.path.exists(scaler_path) and os.path.exists(le_path):
        model = joblib.load(model_path)
        scaler = joblib.load(scaler_path)
        label_encoder = joblib.load(le_path)
        print("✅ ML models loaded successfully")
    else:
        print("⚠️ ML model files not found — running in rule-based mode only")

load_ml_models()

# ──────────── MediaPipe PoseLandmarker Setup ────────────
base_options = python.BaseOptions(
    model_asset_path=os.path.join(BASE_DIR, "pose_landmarker_heavy.task")
)
pose_options = vision.PoseLandmarkerOptions(
    base_options=base_options,
    output_segmentation_masks=False,
    num_poses=1
)
pose_detector = vision.PoseLandmarker.create_from_options(pose_options)

# ──────────── Helper Functions ────────────
def calculate_angle(a, b, c):
    """Calculate angle at point b formed by points a, b, c."""
    a, b, c = np.array(a), np.array(b), np.array(c)
    radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
    angle = np.abs(np.degrees(radians))
    if angle > 180:
        angle = 360 - angle
    return angle


LABEL_DISPLAY = {
    "correct": {"title": "Good Technique ✅", "severity": "good"},
    "poor_footwork": {"title": "Poor Footwork", "severity": "high"},
    "head_falling": {"title": "Head Falling Over", "severity": "high"},
    "away_from_body": {"title": "Playing Away From Body", "severity": "medium"},
}

TIPS = {
    "correct": [
        "Excellent stance! Head is steady and feet are well-positioned.",
        "Maintain this posture — good balance and body alignment.",
        "Keep your eyes level with the ball trajectory."
    ],
    "poor_footwork": [
        "Move your front foot closer to the pitch of the ball.",
        "Practice shadow batting to build muscle memory for footwork.",
        "Ensure your lead foot strides towards the ball, not across.",
        "Work on quick, decisive foot movements rather than staying flat-footed."
    ],
    "head_falling": [
        "Keep your head still and eyes level during the shot.",
        "Practice with a focus on keeping your head over the ball.",
        "Avoid lunging — let the ball come to you.",
        "Strengthen your core to maintain head position through the shot."
    ],
    "away_from_body": [
        "Bring the bat closer to your body when playing defensive shots.",
        "Avoid reaching for the ball with extended arms.",
        "Get into line — move your feet towards the ball first.",
        "Practice playing with soft hands and the bat close to the pad."
    ],
}


def extract_features_from_image(image_bgr):
    """Extract 9 biomechanical features from a BGR numpy array image."""
    # Convert BGR to RGB for MediaPipe 
    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=image_rgb)

    result = pose_detector.detect(mp_image)

    if not result.pose_landmarks or len(result.pose_landmarks) == 0:
        return None, None

    lm = result.pose_landmarks[0]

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

    shoulder_width = abs(left_shoulder[0] - right_shoulder[0])
    if shoulder_width < 0.01:
        return None, None

    features = [
        calculate_angle(left_shoulder, nose, right_shoulder),             # head_angle
        abs(left_ankle[0] - right_ankle[0]) / shoulder_width,            # foot_distance
        calculate_angle(left_hip, left_knee, left_ankle),                 # left_knee_angle
        calculate_angle(right_hip, right_knee, right_ankle),              # right_knee_angle
        abs(left_shoulder[1] - left_hip[1]) / shoulder_width,            # body_tilt
        calculate_angle(left_shoulder, left_elbow, left_wrist),           # left_elbow_angle
        calculate_angle(right_shoulder, right_elbow, right_wrist),        # right_elbow_angle
        abs(left_hip[0] - right_hip[0]) / shoulder_width,                # hip_angle
        abs(left_ankle[1] - right_ankle[1]) / shoulder_width,            # weight_distribution
    ]

    return features, lm


def draw_landmarks_on_image(image_bgr, landmarks):
    """Draw pose landmarks on the image and return as base64 JPEG."""
    annotated = image_bgr.copy()
    h, w = annotated.shape[:2]

    # Convert landmarks to pixel coordinates
    points = []
    for lm_point in landmarks:
        px = int(lm_point.x * w)
        py = int(lm_point.y * h)
        points.append((px, py))

    # MediaPipe Pose connections (standard 33-landmark topology)
    POSE_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 7),
        (0, 4), (4, 5), (5, 6), (6, 8),
        (9, 10),
        (11, 12), (11, 13), (13, 15), (15, 17), (15, 19), (15, 21),
        (12, 14), (14, 16), (16, 18), (16, 20), (16, 22),
        (11, 23), (12, 24), (23, 24),
        (23, 25), (25, 27), (27, 29), (27, 31), (29, 31),
        (24, 26), (26, 28), (28, 30), (28, 32), (30, 32),
    ]

    # Draw connections
    for start_idx, end_idx in POSE_CONNECTIONS:
        if start_idx < len(points) and end_idx < len(points):
            cv2.line(annotated, points[start_idx], points[end_idx], (0, 200, 255), 2)

    # Draw landmarks
    for i, (px, py) in enumerate(points):
        color = (0, 255, 128)
        cv2.circle(annotated, (px, py), 4, color, -1)
        cv2.circle(annotated, (px, py), 6, color, 1)

    _, buffer = cv2.imencode('.jpg', annotated, [cv2.IMWRITE_JPEG_QUALITY, 85])
    return base64.b64encode(buffer).decode('utf-8')


def rule_based_analysis(features):
    """Analyze features with biomechanical rules and return detailed findings."""
    head_angle, foot_distance, left_knee, right_knee, body_tilt, \
        left_elbow, right_elbow, hip_alignment, weight_dist = features

    findings = []

    # Head alignment
    if head_angle < 20:
        findings.append({
            "issue": "Head Misalignment",
            "detail": f"Head angle is {head_angle:.1f}° — head is tilting significantly",
            "severity": "high"
        })
    elif head_angle < 30:
        findings.append({
            "issue": "Slight Head Tilt",
            "detail": f"Head angle is {head_angle:.1f}° — minor alignment issue",
            "severity": "low"
        })

    # Footwork
    if foot_distance < 0.3:
        findings.append({
            "issue": "Feet Too Close",
            "detail": f"Foot spread is {foot_distance:.2f} — feet are too close together for stability",
            "severity": "high"
        })
    elif foot_distance > 2.5:
        findings.append({
            "issue": "Overstretched Stance",
            "detail": f"Foot spread is {foot_distance:.2f} — feet are too far apart",
            "severity": "medium"
        })

    # Knee bend
    avg_knee = (left_knee + right_knee) / 2
    if avg_knee > 170:
        findings.append({
            "issue": "Locked Knees",
            "detail": f"Average knee angle is {avg_knee:.1f}° — knees should be slightly bent",
            "severity": "medium"
        })
    elif avg_knee < 120:
        findings.append({
            "issue": "Excessive Knee Bend",
            "detail": f"Average knee angle is {avg_knee:.1f}° — too much bend reduces shot power",
            "severity": "medium"
        })

    # Body lean
    if body_tilt > 4.0:
        findings.append({
            "issue": "Excessive Forward Lean",
            "detail": f"Body tilt ratio is {body_tilt:.2f} — leaning too far forward",
            "severity": "high"
        })
    elif body_tilt < 1.0:
        findings.append({
            "issue": "Too Upright Stance",
            "detail": f"Body tilt ratio is {body_tilt:.2f} — body is too stiff and upright",
            "severity": "low"
        })

    # Weight distribution
    if weight_dist > 1.5:
        findings.append({
            "issue": "Uneven Weight Distribution",
            "detail": f"Weight offset is {weight_dist:.2f} — weight is not balanced between feet",
            "severity": "medium"
        })

    if not findings:
        findings.append({
            "issue": "Good Technique",
            "detail": "All biomechanical parameters are within acceptable ranges",
            "severity": "good"
        })

    return findings


# ──────────── API Routes ────────────
@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    if "image" not in request.files:
        return jsonify({"error": "No image file uploaded"}), 400

    file = request.files["image"]
    if file.filename == "":
        return jsonify({"error": "Empty filename"}), 400

    # Read image
    file_bytes = np.frombuffer(file.read(), np.uint8)
    image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)
    if image is None:
        return jsonify({"error": "Could not decode image"}), 400

    # Extract features
    features, landmarks = extract_features_from_image(image)
    if features is None:
        return jsonify({
            "error": "No human pose detected in the image. Please upload a clear image of a batsman."
        }), 400

    # Rule-based analysis
    rule_findings = rule_based_analysis(features)

    # ML prediction
    ml_prediction = None
    ml_label = None
    if model is not None and scaler is not None and label_encoder is not None:
        scaled = scaler.transform([features])
        probabilities = model.predict_proba(scaled)[0]
        predicted_idx = np.argmax(probabilities)
        ml_label = label_encoder.inverse_transform([predicted_idx])[0]
        ml_confidence = float(probabilities[predicted_idx])
        display = LABEL_DISPLAY.get(ml_label, {"title": ml_label, "severity": "medium"})
        ml_prediction = {
            "label": ml_label,
            "title": display["title"],
            "confidence": ml_confidence,
            "severity": display["severity"],
            "all_probabilities": {
                label_encoder.inverse_transform([i])[0]: float(p)
                for i, p in enumerate(probabilities)
            }
        }

    # Annotated image
    annotated_b64 = draw_landmarks_on_image(image, landmarks)

    # Tips
    tip_key = ml_label if ml_label else (
        "correct" if len(rule_findings) == 1 and rule_findings[0]["severity"] == "good" else "poor_footwork"
    )
    tips = TIPS.get(tip_key, TIPS["correct"])

    # Feature breakdown
    feature_names = [
        "Head Angle", "Foot Distance", "Left Knee Angle", "Right Knee Angle",
        "Body Tilt", "Left Elbow Angle", "Right Elbow Angle",
        "Hip Alignment", "Weight Distribution"
    ]
    feature_data = [
        {"name": name, "value": round(float(v), 2)}
        for name, v in zip(feature_names, features)
    ]

    return jsonify({
        "ml_prediction": ml_prediction,
        "rule_analysis": rule_findings,
        "features": feature_data,
        "tips": tips,
        "annotated_image": annotated_b64
    })


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "model_loaded": model is not None,
        "classes": list(label_encoder.classes_) if label_encoder else []
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)