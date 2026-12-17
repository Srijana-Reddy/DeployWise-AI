
import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "logistic_risk_model.pkl")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        "logistic_risk_model.pkl not found. "
        "Run train_logistic_model.py first."
    )

model_data = joblib.load(MODEL_PATH)

model = model_data["model"]
FEATURES = model_data["features"]


def calculate_risk(parsed, memories, changes):

    errors = parsed.get("errors", [])
    warnings = parsed.get("warnings", [])
    info = parsed.get("info", [])

    change_text = changes.lower()

    # Extract features from deployment information
    input_data = {
        "error_count": len(errors),
        "warning_count": len(warnings),
        "info_count": len(info),
        "past_failure_count": len(memories),
        "database_change": int("database" in change_text),
        "network_change": int("network" in change_text),
        "config_change": int(
            "config" in change_text or
            "configuration" in change_text
        )
    }

    input_df = pd.DataFrame(
        [input_data],
        columns=FEATURES
    )

    # Predict failure probability
    probabilities = model.predict_proba(input_df)[0]

    classes = list(model.classes_)
    failure_index = classes.index("Failure")

    failure_probability = probabilities[failure_index]

    risk_score = round(failure_probability * 100)

    if risk_score >= 70:
        risk_level = "High"
    elif risk_score >= 35:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    predicted_status = (
        "Failure" if failure_probability >= 0.5
        else "Success"
    )

    # ------------------------------------------
    # FEATURE EXPLAINABILITY
    # ------------------------------------------

    # Find StandardScaler and LogisticRegression
    scaler = next(
        step for step in model.named_steps.values()
        if hasattr(step, "mean_") and hasattr(step, "scale_")
    )

    classifier = next(
        step for step in model.named_steps.values()
        if hasattr(step, "coef_")
    )

    # Convert input features to standardized values
    scaled_values = scaler.transform(input_df)[0]

    # Logistic Regression coefficients
    coefficients = classifier.coef_[0]

    # Binary Logistic Regression coefficients describe
    # the log-odds of classes_[1].
    # Adjust direction so positive means more Failure risk.
    failure_direction = (
        1 if classifier.classes_[1] == "Failure" else -1
    )

    feature_explanations = []

    for feature, actual_value, scaled_value, coefficient in zip(
        FEATURES,
        input_df.iloc[0].tolist(),
        scaled_values,
        coefficients
    ):

        contribution = (
            float(scaled_value) *
            float(coefficient) *
            failure_direction
        )

        feature_explanations.append({
            "feature": feature,
            "value": actual_value,
            "contribution": round(contribution, 4),
            "effect": (
                "Increases failure risk"
                if contribution > 0
                else "Decreases failure risk"
                if contribution < 0
                else "No contribution"
            )
        })

    # Show strongest contributions first
    feature_explanations.sort(
        key=lambda item: abs(item["contribution"]),
        reverse=True
    )

    return {
        "score": risk_score,
        "level": risk_level,
        "predicted_status": predicted_status,
        "features": feature_explanations
    }
