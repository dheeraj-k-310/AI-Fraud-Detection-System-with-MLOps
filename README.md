# Fraud Detection API with CI/CD

This project is a machine learning based fraud detection API built using FastAPI and deployed with DevOps practices like Docker and GitHub Actions.

## Features
- Fraud prediction using ML
- FastAPI backend
- Browser UI for live demo
- CI pipeline with GitHub Actions
- Docker support

## Run locally

### 1. Install dependencies
pip install -r requirements.txt

### 2. Train model
python model/train_model.py

### 3. Start API
uvicorn app.main:app --reload

### 4. Open docs
http://127.0.0.1:8000/docs

### 5. Open UI
http://127.0.0.1:8000/

If you want the plain API message, use:
http://127.0.0.1:8000/api

## Demo flow
1. Open the UI in a browser.
2. Click a sample button or type your own transaction details.
3. Click Predict Risk.
4. Show the result and then open `/docs` to demonstrate the API endpoint.
