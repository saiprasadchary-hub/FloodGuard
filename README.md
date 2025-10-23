
# FloodGuard AI – Smart Flood Forecasting & Response System

## Overview
FloodGuard AI is a Python-based flood prediction prototype that uses rainfall and river level data
to estimate flood risk (Low, Medium, High).

## Tech Stack
- Python
- Flask (for API)
- scikit-learn
- Random Forest Classifier
- Pandas, NumPy

## Accuracy
Model Accuracy: 97.5%

## Usage
1. Install requirements:
   ```bash
   pip install -r requirements.txt
   ```
2. Train model (optional, already trained):
   ```bash
   python flood_model.py
   ```
3. Run API:
   ```bash
   python app.py
   ```
4. Test prediction:
   Visit `http://127.0.0.1:5000/predict?rainfall=120&river_level=8.2`

## Simulation Mode
   ```bash
   python alerts.py
   ```

## Author
Developed for **FloodHackathon 2025** – by Kammari Sai Prasad Chary
