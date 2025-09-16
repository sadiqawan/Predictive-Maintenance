# train_model.py
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
import joblib

# ----- Generate fake training dataset -----
np.random.seed(42)
rows = 1000
temperature = np.random.uniform(40, 90, rows)   # Celsius
vibration = np.random.uniform(0.1, 5.0, rows)   # mm/s
pressure = np.random.uniform(2.0, 10.0, rows)   # bar

# Failure rule (just for demo, you will replace with real history later)
failure = ((temperature > 75) & (vibration > 3.5)) | (pressure > 9)
failure = failure.astype(int)

df = pd.DataFrame({
    "temperature": temperature,
    "vibration": vibration,
    "pressure": pressure,
    "failure": failure
})

# Split data
X = df[["temperature", "vibration", "pressure"]]
y = df["failure"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Train logistic regression
model = LogisticRegression()
model.fit(X_train, y_train)

# Save model + scaler
joblib.dump(model, "maintenance_model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("✅ Model trained and saved (maintenance_model.pkl, scaler.pkl)")
print("Test Accuracy:", model.score(X_test, y_test))
