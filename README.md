# 🌿 Silent Crop Stress Predictor

## 📌 Overview

The Silent Crop Stress Predictor is a web application that helps farmers and researchers identify early signs of crop stress and estimate crop yield using a trained machine learning model. It combines a Flask backend serving predictions from a stacked ensemble regression model with a responsive multi-page frontend covering major crops (Rice, Wheat, Maize, Cotton).

**Live demo:** https://chinmaye-5.github.io/crop_yeild_predictor/

## 🧠 How It Works

- A **stacked ensemble regression model** (`stacked_crop_yield_model.pkl`) is trained on crop-specific data and loaded by the Flask backend at runtime.
- The Flask app (`app.py`) exposes the model's predictions to the frontend, taking in crop-relevant inputs and returning yield/stress estimates.
- The frontend renders crop-specific pages (rice, wheat, maize, cotton) so results are shown in a farmer-friendly, per-crop layout rather than a single generic form.

## 🧑‍💻 Tech Stack

| Layer | Tools Used |
|---|---|
| Backend | Python, Flask |
| Machine Learning | Scikit-learn (stacked ensemble regressor), Pickle for model serialization |
| Frontend | HTML5, CSS3, JavaScript |
| Styling | Custom CSS |
| Hosting | GitHub Pages (frontend) |

## ⚙️ Features

- ✅ Trained ML model predicting crop yield/stress from input features
- ✅ Crop-wise prediction pages (Rice, Wheat, Maize, Cotton)
- ✅ Clean navigation across Home, Crops, Predictions, and About sections
- ✅ Responsive design for desktop and mobile
- ✅ Market impact insights alongside yield predictions

## 🪴 Project Structure

```
crop_yeild_predictor/
│
├── app.py                          # Flask backend serving model predictions
├── stacked_crop_yield_model.pkl    # Trained stacked ensemble ML model
├── requirements.txt                # Python dependencies
│
├── index.html                      # Home page
├── about.html                      # Project mission and goals
├── crops.html                      # Crop overview
├── predictions.html                # Prediction results page
├── rice.html / wheat.html / maize.html / cotton.html
│
├── script.js                       # Frontend interactivity
├── style.css                       # Styling
└── *.jpg                           # Crop and UI images
```

## 🚀 Running Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/Chinmaye-5/crop_yeild_predictor.git
   cd crop_yeild_predictor
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Flask app:
   ```bash
   python app.py
   ```

4. Open your browser to the local address shown in the terminal (typically `http://127.0.0.1:5000`).

## 🌐 Deployment

The static frontend is deployed via GitHub Pages. The Flask backend and ML model run separately for local prediction serving.

## 🤝 Contributors

This project was built collaboratively. Contributions, issues, and pull requests are welcome — fork the repo, create a branch, and submit a PR.
