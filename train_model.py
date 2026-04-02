"""
Train a Random Forest classifier on the extracted cricket stance features.
Supports multi-class classification with cross-validation.
"""
import pandas as pd
import numpy as np
import joblib
import os

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import accuracy_score, classification_report


def main():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(base_dir, "dataset.csv")

    df = pd.read_csv(dataset_path)
    print(f"📊 Total samples: {len(df)}")
    print(f"\nClass distribution:\n{df['label'].value_counts().to_string()}\n")

    feature_cols = [
        "head_angle", "foot_distance",
        "left_knee_angle", "right_knee_angle",
        "body_tilt", "left_elbow_angle", "right_elbow_angle",
        "hip_angle", "weight_distribution"
    ]

    X = df[feature_cols].values
    y = df["label"].values

    # Encode labels
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Split data
    min_class_count = min(np.bincount(y_encoded))
    use_stratify = min_class_count >= 2

    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y_encoded,
        test_size=0.2,
        random_state=42,
        stratify=y_encoded if use_stratify else None
    )

    # Train Random Forest
    model = RandomForestClassifier(
        n_estimators=300,
        max_depth=15,
        min_samples_split=3,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print(f"✅ Test Accuracy: {accuracy * 100:.2f}%\n")
    print("📋 Classification Report:")
    print(classification_report(y_test, y_pred, target_names=le.classes_))

    # Cross-validation
    cv_folds = min(5, min_class_count) if min_class_count >= 2 else 2
    cv_scores = cross_val_score(model, X_scaled, y_encoded, cv=cv_folds)
    print(f"\n🔄 Cross-Validation ({cv_folds}-fold): {cv_scores.mean() * 100:.2f}% ± {cv_scores.std() * 100:.2f}%")

    # Feature importance
    print("\n📊 Feature Importance:")
    for name, imp in sorted(zip(feature_cols, model.feature_importances_), key=lambda x: -x[1]):
        bar = "█" * int(imp * 40)
        print(f"  {name:25s} {imp:.4f} {bar}")

    # Save
    joblib.dump(model, os.path.join(base_dir, "model.pkl"))
    joblib.dump(scaler, os.path.join(base_dir, "scaler.pkl"))
    joblib.dump(le, os.path.join(base_dir, "label_encoder.pkl"))

    print("\n✅ Model, scaler, and label encoder saved!")
    print(f"   Classes: {list(le.classes_)}")


if __name__ == "__main__":
    main()