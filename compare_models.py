
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)

# Load synthetic demo dataset
df = pd.read_csv("deployment_dataset.csv")

X = df.drop("deployment_status", axis=1)
y = df["deployment_status"]

# Same train-test split for all algorithms
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Define ML algorithms
models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(
            class_weight="balanced",
            random_state=42
        )
    ),

    "Decision Tree": DecisionTreeClassifier(
        max_depth=8,
        class_weight="balanced",
        random_state=42
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=200,
        max_depth=8,
        class_weight="balanced",
        random_state=42
    )
}

print("\nMODEL COMPARISON RESULTS")
print("=" * 60)

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test, predictions,
        pos_label="Failure",
        zero_division=0
    )

    recall = recall_score(
        y_test, predictions,
        pos_label="Failure",
        zero_division=0
    )

    f1 = f1_score(
        y_test, predictions,
        pos_label="Failure",
        zero_division=0
    )

    print(f"\nAlgorithm: {name}")
    print(f"Accuracy:  {accuracy:.2f}")
    print(f"Precision: {precision:.2f}")
    print(f"Recall:    {recall:.2f}")
    print(f"F1-score:  {f1:.2f}")

    print("Confusion Matrix:")
    print(confusion_matrix(
        y_test,
        predictions,
        labels=["Failure", "Success"]
    ))

print("\nComparison completed!")
