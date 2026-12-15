# EmoTrackR Backend

A Flask-based REST API for image-based facial emotion recognition using a trained TensorFlow/Keras classification model.

**Live API:** https://emo-track-r-backend.vercel.app  
**Frontend Application:** https://emo-track-r.vercel.app  
**Frontend Repository:** https://github.com/sarahib37/EmoTrackR  
**Backend Repository:** https://github.com/sarahib37/EmoTrackR-backend

---

## 1. Project Overview

EmoTrackR is a facial emotion recognition application that analyses an uploaded facial image and predicts an emotion category using a trained deep learning model.

The backend provides the inference layer of the application. It receives image uploads from the frontend, processes them into the format expected by the trained model, performs prediction and returns the classification result as a JSON response.

The backend is independently deployed and communicates with the frontend through HTTP requests.

## 2. Problem

Human facial expressions communicate emotional information, but interpreting these expressions consistently through manual observation can be subjective and time-consuming.

EmoTrackR explores how computer vision and deep learning can be applied to facial emotion recognition through an accessible web application.

The backend addresses the technical requirements of this process by providing an API that accepts image uploads, preprocesses image data and performs automated emotion classification.

## 3. Technical Approach

### Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| Flask | REST API development |
| TensorFlow / Keras | Loading and running the trained classification model |
| OpenCV | Image decoding, resizing and processing |
| NumPy | Numerical operations and model input preparation |
| Flask-CORS | Cross-origin communication between frontend and backend |
| Vercel | Backend deployment |

### Image Processing Pipeline

The prediction pipeline follows these steps:

1. **Image upload:** The API receives an image through a multipart/form-data POST request.
2. **Image decoding:** OpenCV decodes the uploaded image into an image array.
3. **Image resizing:** The image is resized to 256 × 256 pixels.
4. **Normalization:** Pixel values are converted to floating-point values and scaled to the range [0, 1].
5. **Batch preparation:** A batch dimension is added to the image array.
6. **Model inference:** The preprocessed image is passed to the loaded TensorFlow/Keras model.
7. **Classification:** NumPy's argmax operation identifies the predicted output class.
8. **JSON response:** The predicted emotion is returned to the frontend.

### Prediction Logic

The current implementation maps the model's output classes as follows:

- Class `0` → Happy
- Other output class → Sad

The API currently returns the predicted emotion label rather than a probability or confidence score.

## 4. System Architecture

```mermaid
flowchart TD
    A[User uploads facial image] --> B[React Frontend]
    B --> C[Flask REST API]
    C --> D[OpenCV Image Decoding]
    D --> E[Resize to 256x256]
    E --> F[NumPy Normalization]
    F --> G[TensorFlow/Keras Model]
    G --> H[Argmax Classification]
    H --> I[JSON Response]
    I --> B
    B --> J[Display Predicted Emotion]
```

The frontend and backend are maintained in separate GitHub repositories and deployed independently.

## 5. API Documentation

### Base URL

```text
https://emo-track-r-backend.vercel.app
```

### Endpoint 1: Health Check

**GET /**

Checks whether the API is running and reports whether the model has loaded.

Example response:

```json
{
  "status": "online",
  "message": "Emotion Recognition API is running",
  "model_loaded": true
}
```

### Endpoint 2: Emotion Prediction

**POST /predict**

Accepts an uploaded image and returns the predicted emotion.

**Request format:** `multipart/form-data`

| Parameter | Type | Required |
|---|---|---|
| image | Image file | Yes |

Example using cURL:

```bash
curl -X POST \
  https://emo-track-r-backend.vercel.app/predict \
  -F "image=@face.jpg"
```

Successful response:

```json
{
  "predicted_class": "happy"
}
```

The predicted class may also be `sad`.

**Error responses**

| Status code | Condition |
|---|---|
| 400 | No image was uploaded |
| 400 | Uploaded file could not be decoded as an image |

## 6. Model and Inference

The backend loads the trained model from:

```text
emotion_classification_process.h5
```

The model is loaded using TensorFlow/Keras and used for inference on incoming image data.

The current implementation performs classification using the model's output scores and selects the class with the highest value.

The model's training architecture, dataset composition and independently evaluated performance metrics should be documented alongside the training implementation or evaluation results.

## 7. Project Structure

```text
EmoTrackR-backend/
│
├── src/
│   └── backend/
│
├── app.py
├── emotion_classification_process.h5
├── pyproject.toml
├── uv.lock
├── .python-version
├── .gitignore
└── README.md
```

## 8. Local Development

### Prerequisites

- Python 3.12
- uv package manager
- Git

### Clone the repository

```bash
git clone https://github.com/sarahib37/EmoTrackR-backend.git

cd EmoTrackR-backend
```

### Install dependencies

```bash
uv sync
```

### Start the development server

```bash
uv run flask --app app run --debug
```

The API will be available at:

```text
http://127.0.0.1:5000
```

Test the health-check endpoint:

```bash
curl http://127.0.0.1:5000/
```

**Note:** The trained model file must be available at the path expected by the application before the API can start successfully.

## 9. Deployment

The backend is deployed independently using Vercel.

The deployed API provides the prediction and health-check endpoints consumed by the React frontend.

Deployment URL:

https://emo-track-r-backend.vercel.app

## 10. Current Scope and Limitations

- The current implementation supports two emotion categories: happy and sad.
- Predictions depend on the quality and suitability of the uploaded facial image.
- The API currently returns a class label without a confidence score.
- The model's performance has not been quantified in this README because verified evaluation metrics have not yet been documented.
- The application is an experimental computer vision project and should not be treated as a reliable assessment of a person's actual emotional or psychological state.

## 11. Future Improvements

- Add structured input validation and image size restrictions.
- Improve API error handling and logging.
- Restrict CORS to the intended frontend origin.
- Return prediction probabilities where supported by the model.
- Add automated API and preprocessing tests.
- Document model training, dataset provenance and evaluation metrics.
- Improve model deployment and inference efficiency.

## 12. Related Repository

**Frontend:** [EmoTrackR](https://github.com/sarahib37/EmoTrackR)

**Live Application:** [EmoTrackR Web Application](https://emo-track-r.vercel.app)

---

## Author

**Igwe-Benson Izibediomze Sarah**

Computer Science Graduate | Software Developer | Machine Learning Enthusiast

[GitHub](https://github.com/sarahib37)
