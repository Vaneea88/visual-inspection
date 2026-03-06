#!/usr/bin/env python3
"""
Test Script for Visual Inspection Model
Tests the trained model on sample images
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'backend'))

import torch
from PIL import Image
from main import Autoencoder, transform, device

def test_model():
    """Test the trained model on a few sample images"""

    # Load the model
    model = Autoencoder().to(device)
    model_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'models', 'anomaly_detector.pth')

    if not os.path.exists(model_path):
        print("Model not found. Please train the model first.")
        return

    model.load_state_dict(torch.load(model_path, map_location=device))
    model.eval()

    print("Testing model on sample images...")

    # Test on good images
    good_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'train', 'good')
    good_scores = []

    if os.path.exists(good_dir):
        good_files = [f for f in os.listdir(good_dir) if f.endswith('.jpg')][:5]  # Test first 5

        for filename in good_files:
            img_path = os.path.join(good_dir, filename)
            img = Image.open(img_path).convert('RGB')
            img_tensor = transform(img).unsqueeze(0).to(device)

            with torch.no_grad():
                reconstructed = model(img_tensor)
                mse_loss = torch.nn.MSELoss()
                loss = mse_loss(reconstructed, img_tensor).item()
                good_scores.append(loss)

    # Test on defective images
    defective_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'train', 'defective')
    defective_scores = []

    if os.path.exists(defective_dir):
        defective_files = [f for f in os.listdir(defective_dir) if f.endswith('.jpg')][:5]  # Test first 5

        for filename in defective_files:
            img_path = os.path.join(defective_dir, filename)
            img = Image.open(img_path).convert('RGB')
            img_tensor = transform(img).unsqueeze(0).to(device)

            with torch.no_grad():
                reconstructed = model(img_tensor)
                mse_loss = torch.nn.MSELoss()
                loss = mse_loss(reconstructed, img_tensor).item()
                defective_scores.append(loss)

    if good_scores and defective_scores:
        avg_good = sum(good_scores) / len(good_scores)
        avg_defective = sum(defective_scores) / len(defective_scores)

        print(f"Average reconstruction error for good images: {avg_good:.4f}")
        print(f"Average reconstruction error for defective images: {avg_defective:.4f}")
        print(f"Difference: {avg_defective - avg_good:.4f}")

        if avg_good < avg_defective:
            print("✅ Model is working correctly - good images have lower reconstruction error!")
        else:
            print("⚠️  Model may need more training - good images should have lower error than defective ones")
    else:
        print("No test images found. Please generate sample data first.")

if __name__ == "__main__":
    test_model()