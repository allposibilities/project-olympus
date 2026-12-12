import os
from flask import Flask

app = Flask(__name__)

@app.get("/health")
def health():
    return {"status":"ok"}

@app.get("/")
def home():
    return {
        "application":os.getenv("OLYMPUS_APP_NAME","Olympus-api"),
        "environment":os.getenv("OLYMPUS_ENV","desarrollo"),
        "version":"0.1"
    }

