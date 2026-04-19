import time
from model.versioning import load_model
import pandas as pd

def predict_single(data):
    model = load_model()
    
    for _ in range(3):
        try:
            values = [[data['feature1'], data['feature2']]]
            return model.predict(values).tolist()
        except:
            time.sleep(1)
    
    return {"error": "Prediction failed"}

def predict_batch(df):
    model = load_model()
    return model.predict(df).tolist()