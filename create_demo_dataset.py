
import pandas as pd
import numpy as np

# Reproducible demo dataset
np.random.seed(42)

n = 1000

# Generate deployment features
errors = np.random.poisson(0.9, n)
warnings = np.random.poisson(1.5, n)
info = np.random.randint(2, 30, n)
past_failures = np.random.poisson(0.5, n)

database_change = np.random.binomial(1, 0.30, n)
network_change = np.random.binomial(1, 0.20, n)
config_change = np.random.binomial(1, 0.40, n)

# Synthetic risk relationship
risk_signal = (
    -3
    + 0.75 * errors
    + 0.25 * warnings
    + 0.65 * past_failures
    + 0.55 * database_change
    + 0.35 * network_change
    + 0.30 * config_change
    + 0.18 * errors * database_change
)

# Convert risk signal into failure probability
probability = 1 / (1 + np.exp(-risk_signal))

# Generate synthetic outcomes
failure = np.random.binomial(1, probability)

# Create dataset
df = pd.DataFrame({
    "error_count": errors,
    "warning_count": warnings,
    "info_count": info,
    "past_failure_count": past_failures,
    "database_change": database_change,
    "network_change": network_change,
    "config_change": config_change,
    "deployment_status": np.where(
        failure == 1, "Failure", "Success"
    )
})

# Save CSV
df.to_csv("deployment_dataset.csv", index=False)

print("Demo dataset created successfully!")
print("Dataset shape:", df.shape)
print("\nFirst 5 records:")
print(df.head())

print("\nDeployment status distribution:")
print(df["deployment_status"].value_counts())
