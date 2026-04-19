from fastapi import FastAPI, Request, Header, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
import time
import json
import os
import pandas as pd

from model.predict import predict_single
from model.versioning import rollback_model
from app.auth import create_token, verify_token
from app.cache import get_cache, set_cache

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs("data", exist_ok=True)

# Middleware logging
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start = time.time()
    response = await call_next(request)
    print(f"{request.method} {request.url.path} - {time.time()-start:.4f}s")
    return response

# Login
@app.get("/login")
def login():
    return {"token": create_token("user")}

# Auth check
def auth_check(token):
    return verify_token(token)

# Predict
@app.post("/v1/predict")
def predict_api(data: dict, authorization: str = Header(None)):
    
    if not auth_check(authorization):
        return {"error": "Unauthorized"}

    key = str(data)

    cached = get_cache(key)
    if cached:
        return {"prediction": cached, "cached": True}

    result = predict_single(data)

    set_cache(key, result)

    return {"prediction": result, "cached": False}

# Feedback
@app.post("/feedback")
def feedback(data: dict):
    with open("data/feedback.json", "a") as f:
        f.write(json.dumps(data) + "\n")
    return {"message": "Feedback saved"}

# Upload CSV
@app.post("/upload")
def upload(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)
    df.to_csv("data/uploaded.csv", index=False)
    return {"rows": len(df), "columns": list(df.columns)}

# Rollback
@app.post("/rollback")
def rollback(version: str):
    if rollback_model(version):
        return {"message": "Rolled back"}
    return {"error": "Version not found"}

# Health
@app.get("/health")
def health():
    return {"status": "running"}

@app.get("/")
def home():
    return {"message": "AI System Running 🚀"}
