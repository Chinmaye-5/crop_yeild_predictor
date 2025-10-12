from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd

app = Flask(__name__, template_folder='../frontend/pages', static_folder='../frontend/assets')

# Load the trained model when the app starts
try:
    model = joblib.load('../stacked_crop_yield_model (1).pkl')
    print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

# Route for the home page
@app.route('/')
def home():
    return render_template('index.html')

# Route for the prediction page
@app.route('/predict_page')
def predict_page():
    return render_template('predict.html')

# Route for the about page
@app.route('/about')
def about_page():
    return render_template('about.html')

# API endpoint to handle predictions
@app.route('/api/predict', methods=['POST'])
def api_predict():
    if model is None:
        return jsonify({"error": "Model is not available."}), 500

    try:
        data = request.get_json()
        
        # Prepare the input data for the model
        input_data = pd.DataFrame([data])
        
        # Make the prediction
        prediction = model.predict(input_data)
        
        return jsonify({"predicted_yield": prediction[0]})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)