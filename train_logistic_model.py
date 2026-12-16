
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Load synthetic deployment dataset
df = pd.read_csv("deployment_dataset.csv")

# 2. Separate input features and target
X = df.drop("deployment_status", axis=1)
y = df["deployment_status"]

# 3. Split dataset: 80% training, 20% testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 4. Create Logistic Regression pipeline
model = make_pipeline(
    StandardScaler(),
    LogisticRegression(
        class_weight="balanced",
        random_state=42,
        max_iter=1000
    )
)

# 5. Train model
model.fit(X_train, y_train)

# 6. Test model
predictions = model.predict(X_test)

# 7. Evaluate performance
print("Logistic Regression Training Completed!")

print(
    "Accuracy:",
    accuracy_score(y_test, predictions)
)

print("\nClassification Report:")
print(classification_report(y_test, predictions))

print("\nConfusion Matrix:")
print(
    confusion_matrix(
        y_test,
        predictions,
        labels=["Failure", "Success"]
    )
)

# 8. Save trained model and feature names
joblib.dump(
    {
        "model": model,
        "features": list(X.columns)
    },
    "logistic_risk_model.pkl"
)

print("\nModel saved as logistic_risk_model.pkl")
