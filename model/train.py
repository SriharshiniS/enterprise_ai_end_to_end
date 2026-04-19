import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
import os

df = pd.DataFrame({
    "feature1": [1,2,3,4,5],
    "feature2": [5,4,3,2,1],
    "target": [2,3,4,5,6]
})

X = df[['feature1', 'feature2']]
y = df['target']

model = LinearRegression()
model.fit(X, y)

os.makedirs("model/versions", exist_ok=True)
joblib.dump(model, "model/versions/model_v1.pkl")

print("Model trained!")