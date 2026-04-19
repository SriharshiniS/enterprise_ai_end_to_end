import joblib
import os

CURRENT_MODEL = "model/versions/model_v1.pkl"

def load_model():
    return joblib.load(CURRENT_MODEL)

def rollback_model(version):
    global CURRENT_MODEL
    path = f"model/versions/{version}"
    if os.path.exists(path):
        CURRENT_MODEL = path
        return True
    return False