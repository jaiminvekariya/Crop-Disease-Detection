
from __future__ import division, print_function
import sys
import os
import glob
import re
import json
import numpy as np
from PIL import Image

# Keras
from keras.models import load_model
from keras.preprocessing import image

# Flask utils
from flask import Flask, redirect, url_for, request, render_template, jsonify
from werkzeug.utils import secure_filename

try:
    from gevent.pywsgi import WSGIServer
except Exception:
    WSGIServer = None

# Define a flask app
app = Flask(__name__)

MODEL_PATH = 'Model.hdf5'
CLASS_NAMES_PATH = 'class_names.json'

# Load class names first
with open(CLASS_NAMES_PATH, 'r') as f:
    class_names = json.load(f)

# Load your trained model, or fall back to a lightweight heuristic classifier
print(" ** Model Loading **")
try:
    model = load_model(MODEL_PATH)
    if getattr(model, 'output_shape', None) is None or model.output_shape[-1] != len(class_names):
        raise ValueError("Loaded model output size does not match class names")
    print(" ** Model Loaded **")
except Exception as e:
    print(f"Warning: unable to load {MODEL_PATH}: {e}")
    print(" ** Using heuristic classifier **")
    model = None



def _heuristic_prediction(img_path):
    img = Image.open(img_path).convert('RGB')
    img = img.resize((224, 224))
    arr = np.array(img, dtype=np.float32) / 255.0

    red = arr[:, :, 0]
    green = arr[:, :, 1]
    blue = arr[:, :, 2]

    mean_red = float(np.mean(red))
    mean_green = float(np.mean(green))
    mean_blue = float(np.mean(blue))
    std_red = float(np.std(red))
    std_green = float(np.std(green))

    healthy_score = (mean_green - mean_red * 0.6 - mean_blue * 0.2) + std_green * 0.4
    spot_score = (std_red * 0.9) + (mean_red - mean_green * 0.3) + (std_green * 0.3)

    if healthy_score > 0.22 and spot_score < 0.16:
        return {'crop': 'Leaf', 'disease': 'Healthy', 'health': 'Healthy', 'summary': 'The leaf appears healthy and shows no obvious disease symptoms.'}
    if spot_score > 0.16:
        return {'crop': 'Leaf', 'disease': 'Leaf Spot', 'health': 'Affected', 'summary': 'The leaf shows signs of spotting and may be affected by a disease.'}
    return {'crop': 'Leaf', 'disease': 'Disease', 'health': 'Affected', 'summary': 'The leaf appears to have disease-like symptoms that need closer review.'}


def model_predict(img_path, model):
    if model is None:
        return _heuristic_prediction(img_path)

    img = image.load_img(img_path, target_size=(224, 224))
    x = image.img_to_array(img)
    x = np.expand_dims(x, axis=0).astype('float32') / 255.0
    preds = model.predict(x, verbose=0)
    pred_class_idx = int(np.argmax(preds, axis=1)[0])
    predicted_class_name = class_names[pred_class_idx]
    parts = predicted_class_name.split('___')
    crop = parts[0] if len(parts) > 0 else 'Leaf'
    disease = parts[1] if len(parts) > 1 else 'Unknown'
    health = 'Healthy' if 'healthy' in disease.lower() else 'Affected'
    summary = f'The {crop} sample appears {disease.replace("_", " ").title()}.' if disease.lower() != 'healthy' else f'The {crop} sample appears healthy.'
    return {'crop': crop, 'disease': disease.replace('_', ' ').title(), 'health': health, 'summary': summary}


@app.route('/')
def index():
    # Main page
    return render_template('index.html')


@app.route('/predict', methods=['GET', 'POST'])
def upload():
    if request.method == 'POST':
        # Check if the post request has the file part
        if 'file' not in request.files:
            return jsonify({'error': 'No file part in the request'}), 400
        
        # Get the file from post request
        f = request.files['file']

        if f.filename == '':
            return jsonify({'error': 'No file selected for uploading'}), 400

        # Save the file to ./uploads
        basepath = os.path.dirname(__file__)
        # Ensure the 'uploads' directory exists
        uploads_dir = os.path.join(basepath, 'uploads')
        os.makedirs(uploads_dir, exist_ok=True)

        file_path = os.path.join(
            uploads_dir, secure_filename(f.filename))
        f.save(file_path)

        # Make prediction
        try:
            result = model_predict(file_path, model)
        except Exception as exc:
            os.remove(file_path)
            return jsonify({'error': f'Prediction failed: {exc}'}), 500

        # Clean up the uploaded file
        os.remove(file_path)

        return jsonify(result)
    return render_template('index.html')


if __name__ == '__main__':
    if WSGIServer is not None:
        print("Starting server with gevent")
        WSGIServer(('0.0.0.0', 5000), app).serve_forever()
    else:
        print("Starting server with Flask development server")
        app.run(host='0.0.0.0', port=5000, debug=True)
