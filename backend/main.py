from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import torch
import torch.nn as nn
import torchvision.transforms as transforms
from PIL import Image
import io
import os
import numpy as np
from pathlib import Path

app = FastAPI(title="Visual Inspection API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Simple Autoencoder for anomaly detection
class Autoencoder(nn.Module):
    def __init__(self):
        super(Autoencoder, self).__init__()
        self.encoder = nn.Sequential(
            nn.Conv2d(3, 16, 3, stride=2, padding=1),
            nn.ReLU(),
            nn.Conv2d(16, 32, 3, stride=2, padding=1),
            nn.ReLU(),
            nn.Conv2d(32, 64, 3, stride=2, padding=1),
            nn.ReLU()
        )
        self.decoder = nn.Sequential(
            nn.ConvTranspose2d(64, 32, 3, stride=2, padding=1, output_padding=1),
            nn.ReLU(),
            nn.ConvTranspose2d(32, 16, 3, stride=2, padding=1, output_padding=1),
            nn.ReLU(),
            nn.ConvTranspose2d(16, 3, 3, stride=2, padding=1, output_padding=1),
            nn.Sigmoid()
        )

    def forward(self, x):
        encoded = self.encoder(x)
        decoded = self.decoder(encoded)
        return decoded

# Global model variable
model = None
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Image preprocessing
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])

def load_model():
    global model
    model_path = Path("models/anomaly_detector.pth")
    if model_path.exists():
        model = Autoencoder().to(device)
        model.load_state_dict(torch.load(model_path, map_location=device))
        model.eval()
        print("Model loaded successfully")
    else:
        print("No trained model found")

@app.on_event("startup")
async def startup_event():
    load_model()

@app.get("/")
async def root():
    return {"message": "Visual Inspection API", "status": "running"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    if not file:
        raise HTTPException(status_code=400, detail="No file uploaded")

    try:
        # Read image
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data)).convert('RGB')
        image_tensor = transform(image).unsqueeze(0).to(device)

        if model is None:
            return {"prediction": "unknown", "confidence": 0.0, "message": "Model not trained yet"}

        # Get reconstruction
        with torch.no_grad():
            reconstructed = model(image_tensor)

        # Calculate reconstruction error (anomaly score)
        mse_loss = nn.MSELoss()
        loss = mse_loss(reconstructed, image_tensor).item()

        # Simple threshold for anomaly detection
        threshold = 0.01  # This should be tuned based on training data
        is_anomaly = loss > threshold

        return {
            "prediction": "defective" if is_anomaly else "good",
            "confidence": float(loss),
            "threshold": threshold
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")

@app.post("/train")
async def train_endpoint(good_files: list[UploadFile] = File(...), defective_files: list[UploadFile] = File(...)):
    # This is a simplified training endpoint
    # In a real implementation, you'd want proper training with epochs, validation, etc.

    try:
        # Save uploaded images
        data_dir = Path("data/train")
        good_dir = data_dir / "good"
        defective_dir = data_dir / "defective"

        good_dir.mkdir(parents=True, exist_ok=True)
        defective_dir.mkdir(parents=True, exist_ok=True)

        for file in good_files:
            file_path = good_dir / file.filename
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)

        for file in defective_files:
            file_path = defective_dir / file.filename
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)

        # Trigger training (simplified)
        train_model()

        return {"message": "Training completed", "status": "success"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Training failed: {str(e)}")

def train_model():
    # Simplified training function
    global model

    # Load training data
    good_images = []
    defective_images = []

    good_dir = Path("data/train/good")
    defective_dir = Path("data/train/defective")

    for img_path in good_dir.glob("*.jpg"):
        img = Image.open(img_path).convert('RGB')
        good_images.append(transform(img))

    for img_path in defective_dir.glob("*.jpg"):
        img = Image.open(img_path).convert('RGB')
        defective_images.append(transform(img))

    if not good_images:
        print("No training data found")
        return

    # For anomaly detection, we train only on good images
    train_data = torch.stack(good_images)

    # Initialize model
    model = Autoencoder().to(device)
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

    # Training loop (simplified)
    model.train()
    for epoch in range(10):  # Just 10 epochs for demo
        for img in train_data:
            img = img.unsqueeze(0).to(device)
            optimizer.zero_grad()
            output = model(img)
            loss = criterion(output, img)
            loss.backward()
            optimizer.step()

    # Save model
    model_path = Path("models")
    model_path.mkdir(exist_ok=True)
    torch.save(model.state_dict(), model_path / "anomaly_detector.pth")
    print("Model trained and saved")