from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
import cv2

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'status': 'online',
        'message': 'Emotion Recognition API is running',
        'model_loaded': model is not None
    })

# Load your TensorFlow model
model = tf.keras.models.load_model('./emotion_classification_process.h5')

@app.route('/predict', methods=['POST'])
def predict():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400

    file = request.files['image']

    image = cv2.imdecode(
        np.frombuffer(file.read(), np.uint8),
        cv2.IMREAD_COLOR
    )

    if image is None:
        return jsonify({'error': 'Invalid image file'}), 400

    resized_image = cv2.resize(image, (256, 256))
    image_array = resized_image.astype(np.float32) / 255.0

    prediction = model.predict(
        np.expand_dims(image_array, axis=0),
        verbose=0
    )

    predicted_class = np.argmax(prediction, axis=1)[0]
    emotion = 'happy' if predicted_class == 0 else 'sad'

    return jsonify({'predicted_class': emotion})

if __name__ == '__main__':
    app.run(debug=True)
