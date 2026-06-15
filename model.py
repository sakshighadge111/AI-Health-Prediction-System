import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Sample Dataset
data = {
    "Glucose": [80, 90, 100, 120, 150, 180, 200],
    "Cholesterol": [150, 170, 180, 200, 220, 250, 300],
    "Haemoglobin": [14, 13, 12, 12, 11, 10, 9],
    "Risk": [0, 0, 0, 0, 1, 1, 1]
}

df = pd.DataFrame(data)

X = df[["Glucose", "Cholesterol", "Haemoglobin"]]
y = df["Risk"]

# Train Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

# Prediction Function
def predict_health(glucose, cholesterol, haemoglobin):

    prediction = model.predict(
        [[glucose, cholesterol, haemoglobin]]
    )

    if prediction[0] == 1:
        return "High Health Risk"
    else:
        return "Healthy"