from flask import Flask, request, jsonify
from flask_cors import CORS
import tensorflow as tf
import numpy as np
import cv2

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Load your TensorFlow model
model = tf.keras.models.load_model('./emotion_classification_process.h5')

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']
    image = cv2.imdecode(np.frombuffer(file.read(), np.uint8), -1)  # Read image using cv2
    resized_image = cv2.resize(image, (256, 256))  # Resize image to match model input shape
    image_array = resized_image / 255.0  # Normalize image

    prediction = model.predict(np.expand_dims(image_array, axis=0))
    predicted_class = np.argmax(prediction, axis=1)[0]

    # Determine the emotion
    emotion = 'happy' if predicted_class == 0 else 'sad'

    return jsonify({'predicted_class': emotion})

if __name__ == '__main__':
    app.run(debug=True)
