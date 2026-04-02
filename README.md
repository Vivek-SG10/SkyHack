# 🏏 CricketAI — Batsman Stance Analyzer

AI-powered cricket batsman stance analysis using **MediaPipe Pose Estimation** and **Random Forest Classification**. Upload an image of a batsman during shot execution to get instant feedback on technique.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Flask](https://img.shields.io/badge/Flask-2.3-green)
![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10-orange)

## 🎯 Features

- **4 Technique Classes**: Good Technique, Poor Footwork, Head Falling Over, Playing Away From Body
- **9 Biomechanical Features**: Head angle, foot distance, knee angles, body tilt, elbow angles, hip alignment, weight distribution
- **33 Pose Landmarks**: Full body skeleton detection via MediaPipe
- **Rule-Based + ML Analysis**: Dual analysis system for comprehensive feedback
- **Coaching Tips**: Actionable tips for improving technique
- **Pose Overlay**: Visual annotation showing detected body landmarks

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Prepare Training Data

Place images in the `data/` folder with subfolders as class labels:

```
data/
├── correct/          # Good technique images
├── poor_footwork/    # Poor footwork images
├── head_falling/     # Head falling images
└── away_from_body/   # Away from body images
```

### 3. Build Dataset & Train Model

```bash
python create_dataset.py
python train_model.py
```

### 4. Run the Server

```bash
python app.py
```

Open **http://localhost:5000** in your browser.

## 📡 API Endpoints

### `POST /api/analyze`

Upload an image for analysis.

**Request:** `multipart/form-data` with field `image`

**Response:**
```json
{
  "ml_prediction": {
    "label": "poor_footwork",
    "title": "Poor Footwork",
    "confidence": 0.85,
    "severity": "high",
    "all_probabilities": { ... }
  },
  "rule_analysis": [
    { "issue": "Feet Too Close", "detail": "...", "severity": "high" }
  ],
  "features": [
    { "name": "Head Angle", "value": 25.3 }
  ],
  "tips": ["Move your front foot closer to the pitch..."],
  "annotated_image": "<base64 JPEG>"
}
```

### `GET /api/health`

Check server status and loaded model info.

## ☁️ Deployment

### Render (Recommended)

1. Push code to GitHub
2. Connect repo on [render.com](https://render.com)
3. It auto-detects `render.yaml` — deploy!

### Railway

1. Push code to GitHub
2. Create new project on [railway.app](https://railway.app)
3. It auto-detects `Procfile` — deploy!

### Manual (Any VPS)

```bash
pip install -r requirements.txt
gunicorn app:app --bind 0.0.0.0:5000 --workers 2
```

## 📁 Project Structure

```
├── app.py                 # Flask API + pose analysis
├── create_dataset.py      # Feature extraction from images
├── train_model.py         # ML model training
├── model.pkl              # Trained Random Forest model
├── scaler.pkl             # Feature scaler
├── label_encoder.pkl      # Label encoder
├── dataset.csv            # Extracted features dataset
├── requirements.txt       # Python dependencies
├── Procfile               # Deployment process file
├── render.yaml            # Render.com config
├── data/                  # Training images (by class)
└── static/
    ├── index.html         # Frontend UI
    ├── style.css          # Styles
    └── script.js          # Frontend logic
```

## 🛠 Tech Stack

| Component | Technology |
|-----------|-----------|
| Backend | Flask, Python 3.11 |
| Pose Estimation | MediaPipe |
| ML Model | scikit-learn (Random Forest) |
| Frontend | HTML, CSS, JavaScript |
| Deployment | Gunicorn, Render/Railway |
