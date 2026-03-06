# Visual Inspection Quality Control Software

A machine learning-powered visual inspection system that can detect defects and anomalies in images. The system allows training on good and defective images to continuously improve detection accuracy.

## Features

- **Image Upload & Analysis**: Web interface for uploading images and real-time defect detection
- **Training System**: Upload and label images as good or defective to train the model
- **ML Model**: PyTorch-based anomaly detection using autoencoders and transfer learning
- **REST API**: FastAPI backend for model inference and training
- **Web UI**: React-based frontend for easy interaction
- **Local Deployment**: Runs entirely on your machine

## Project Structure

```
├── backend/           # FastAPI backend
├── frontend/          # React web interface
├── models/           # Trained ML models
├── data/             # Training and test data
│   ├── train/
│   │   ├── good/     # Good quality images
│   │   └── defective/# Defective images
│   └── test/         # Test images
└── scripts/          # Training and utility scripts
```

## Quick Start

1. Generate sample training data:
   ```bash
   cd backend && source venv/bin/activate
   python ../scripts/generate_sample_data.py
   ```

3. Test the model (optional):
   ```bash
   cd backend && source venv/bin/activate
   python ../scripts/test_model.py
   ```

3. Start the backend API:
   ```bash
   cd backend && source venv/bin/activate && uvicorn main:app --reload
   ```

4. Start the frontend web interface:
   ```bash
   cd frontend && npm start
   ```

5. Open your browser to `http://localhost:3000`

## Usage

1. **Training**: The model has been pre-trained on sample data. You can upload additional images of good and defective products to improve accuracy.

2. **Inspection**: Upload new images to check for defects. The system will analyze them and provide a quality assessment with confidence scores.

3. **Continuous Learning**: Add more training data through the web interface to improve the model's accuracy over time.

## How It Works

The system uses an **autoencoder neural network** for anomaly detection:

1. **Training**: The model learns to reconstruct "good" images with minimal error
2. **Detection**: When presented with a new image, the model tries to reconstruct it
3. **Analysis**: Higher reconstruction error indicates potential defects

**Understanding Results**:
- **Good Quality**: Low reconstruction error (< 0.01)
- **Defective**: High reconstruction error (> 0.01)
- **Confidence Score**: Lower scores = more confident in "good" classification

The model improves with more training data - upload your own good/defective images for better accuracy!

## Sample Data

The system includes a data generation script that creates synthetic training images:

- **Good Products**: Clean, uniform circular components
- **Defective Products**: Components with various defects:
  - Scratches (dark lines)
  - Stains (colored spots)
  - Dents (dark circular areas)
  - Cracks (jagged lines)

Run the sample data generator:
```bash
cd backend && source venv/bin/activate
python ../scripts/generate_sample_data.py
```

This creates 50 good and 50 defective images for training.