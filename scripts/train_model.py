#!/usr/bin/env python3
"""
Training Script for Visual Inspection Model
Trains the autoencoder on the sample data
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'backend'))

from main import train_model

if __name__ == "__main__":
    print("Starting model training...")
    train_model()
    print("Training complete! Model saved to models/anomaly_detector.pth")