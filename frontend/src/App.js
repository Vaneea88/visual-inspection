import React, { useState } from 'react';
import { Container, Typography, Box, Button, Paper, Grid, Card, CardContent, LinearProgress } from '@mui/material';
import { CloudUpload, Assessment } from '@mui/icons-material';
import axios from 'axios';

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [trainingFiles, setTrainingFiles] = useState({ good: [], defective: [] });

  const handleFileSelect = (event) => {
    setSelectedFile(event.target.files[0]);
  };

  const handlePredict = async () => {
    if (!selectedFile) return;

    setLoading(true);
    const formData = new FormData();
    formData.append('file', selectedFile);

    try {
      const response = await axios.post('/predict', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      setPrediction(response.data);
    } catch (error) {
      console.error('Prediction failed:', error);
      setPrediction({ prediction: 'error', message: 'Failed to analyze image' });
    }
    setLoading(false);
  };

  const handleTrainingFileSelect = (type) => (event) => {
    setTrainingFiles(prev => ({
      ...prev,
      [type]: Array.from(event.target.files)
    }));
  };

  const handleTrain = async () => {
    setLoading(true);
    const formData = new FormData();

    trainingFiles.good.forEach(file => formData.append('good_files', file));
    trainingFiles.defective.forEach(file => formData.append('defective_files', file));

    try {
      await axios.post('/train', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      alert('Training completed successfully!');
    } catch (error) {
      console.error('Training failed:', error);
      alert('Training failed. Please try again.');
    }
    setLoading(false);
  };

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h3" component="h1" gutterBottom align="center">
        Visual Inspection Quality Control
      </Typography>

      <Grid container spacing={4}>
        {/* Training Section */}
        <Grid item xs={12} md={6}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h5" gutterBottom>
              <Assessment sx={{ mr: 1 }} />
              Train Model
            </Typography>

            <Box sx={{ mb: 2 }}>
              <Typography variant="subtitle1" gutterBottom>Good Images:</Typography>
              <Button variant="outlined" component="label" fullWidth>
                <CloudUpload sx={{ mr: 1 }} />
                Upload Good Images
                <input type="file" multiple accept="image/*" hidden onChange={handleTrainingFileSelect('good')} />
              </Button>
              {trainingFiles.good.length > 0 && (
                <Typography variant="body2" sx={{ mt: 1 }}>
                  {trainingFiles.good.length} files selected
                </Typography>
              )}
            </Box>

            <Box sx={{ mb: 2 }}>
              <Typography variant="subtitle1" gutterBottom>Defective Images:</Typography>
              <Button variant="outlined" component="label" fullWidth>
                <CloudUpload sx={{ mr: 1 }} />
                Upload Defective Images
                <input type="file" multiple accept="image/*" hidden onChange={handleTrainingFileSelect('defective')} />
              </Button>
              {trainingFiles.defective.length > 0 && (
                <Typography variant="body2" sx={{ mt: 1 }}>
                  {trainingFiles.defective.length} files selected
                </Typography>
              )}
            </Box>

            <Button
              variant="contained"
              fullWidth
              onClick={handleTrain}
              disabled={loading || (trainingFiles.good.length === 0 && trainingFiles.defective.length === 0)}
            >
              Start Training
            </Button>
          </Paper>
        </Grid>

        {/* Prediction Section */}
        <Grid item xs={12} md={6}>
          <Paper elevation={3} sx={{ p: 3 }}>
            <Typography variant="h5" gutterBottom>
              <CloudUpload sx={{ mr: 1 }} />
              Inspect Image
            </Typography>

            <Box sx={{ mb: 2 }}>
              <Button variant="outlined" component="label" fullWidth>
                Select Image
                <input type="file" accept="image/*" hidden onChange={handleFileSelect} />
              </Button>
              {selectedFile && (
                <Typography variant="body2" sx={{ mt: 1 }}>
                  Selected: {selectedFile.name}
                </Typography>
              )}
            </Box>

            {selectedFile && (
              <Box sx={{ mb: 2 }}>
                <img
                  src={URL.createObjectURL(selectedFile)}
                  alt="Selected"
                  style={{ maxWidth: '100%', maxHeight: '200px', objectFit: 'contain' }}
                />
              </Box>
            )}

            <Button
              variant="contained"
              fullWidth
              onClick={handlePredict}
              disabled={!selectedFile || loading}
            >
              Analyze Image
            </Button>

            {loading && <LinearProgress sx={{ mt: 2 }} />}

            {prediction && (
              <Card sx={{ mt: 2, bgcolor: prediction.prediction === 'good' ? 'success.light' : 'error.light' }}>
                <CardContent>
                  <Typography variant="h6">
                    Result: {prediction.prediction === 'good' ? 'Good Quality' : 'Defective'}
                  </Typography>
                  {prediction.confidence && (
                    <Typography variant="body2">
                      Confidence: {prediction.confidence.toFixed(4)}
                    </Typography>
                  )}
                  {prediction.message && (
                    <Typography variant="body2" color="text.secondary">
                      {prediction.message}
                    </Typography>
                  )}
                </CardContent>
              </Card>
            )}
          </Paper>
        </Grid>
      </Grid>
    </Container>
  );
}

export default App;