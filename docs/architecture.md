# EmoTrackR – System Architecture

## 1. Overview

EmoTrackR uses a decoupled client-server architecture consisting of a React frontend and a Flask-based backend.

The frontend provides the user interface for image submission and prediction display, while the backend handles image processing and emotion classification using a trained TensorFlow/Keras model.

Both components are maintained in separate GitHub repositories and deployed independently using Vercel.

## 2. System Components

### 2.1 Frontend Application

**Technology:** React, JavaScript, Axios, Redux

**Repository:** https://github.com/sarahib37/EmoTrackR

**Deployment:** https://emo-track-r.vercel.app/

Responsibilities:

- Provides the user interface.
- Accepts facial image submissions.
- Sends image data to the backend through HTTP requests.
- Receives prediction responses.
- Displays the classification result to the user.

### 2.2 Backend API

**Technology:** Python, Flask, Flask-CORS

**Repository:** https://github.com/sarahib37/EmoTrackR-backend

**Deployment:** https://emo-track-r-backend.vercel.app/

Responsibilities:

- Exposes HTTP endpoints for application communication.
- Receives uploaded image files.
- Validates image input.
- Performs image preprocessing.
- Passes processed image data to the trained model.
- Returns the predicted emotion as a JSON response.

### 2.3 Machine Learning Model

**Framework:** TensorFlow/Keras

**Model artifact:** `emotion_classification_process.h5`

The backend loads the trained model and uses it to perform inference on preprocessed image data.

The current implementation maps the model's output classes to two labels:

- Class 0: Happy
- Other class: Sad

The model architecture and training configuration are documented separately in [Model Training](model-training.md).

## 3. System Architecture Diagram

```mermaid
flowchart TD
    U[User] --> FE[React Frontend]
    FE --> UI[Image Submission Interface]
    UI --> AX[Axios HTTP Request]
    AX --> API[Flask REST API]
    API --> VAL[Image Input Validation]
    VAL --> CV[OpenCV Image Decoding]
    CV --> PRE[Image Preprocessing]
    PRE --> MODEL[TensorFlow/Keras Model]
    MODEL --> CLASS[Argmax Classification]
    CLASS --> RES[JSON Prediction Response]
    RES --> FE
    FE --> DISPLAY[Display Emotion Result]
```

## 4. Image Processing and Inference Workflow

The backend processes incoming image data through the following stages:

### Stage 1: Image Submission

The frontend submits an image to the backend through the prediction endpoint using a multipart/form-data HTTP request.

### Stage 2: Image Decoding

OpenCV decodes the uploaded image into a numerical image array.

### Stage 3: Image Resizing

The decoded image is resized to 256 × 256 pixels to match the input dimensions expected by the current inference implementation.

### Stage 4: Pixel Normalization

Image pixel values are converted to 32-bit floating-point values and normalized by dividing by 255.

This scales the pixel values from the original 0–255 range to approximately 0–1.

### Stage 5: Batch Dimension Preparation

NumPy adds a batch dimension to the image array before model inference.

### Stage 6: Model Inference

The processed image is passed to the loaded TensorFlow/Keras model using its prediction method.

### Stage 7: Classification

The model output is processed using NumPy's `argmax` function to identify the predicted class.

The resulting class is mapped to either `happy` or `sad`.

### Stage 8: Response Delivery

The backend returns the predicted emotion in JSON format. The frontend receives the response and presents the result to the user.

## 5. API Communication

The frontend and backend communicate through HTTP requests.

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API health check |
| POST | `/predict` | Facial emotion prediction |

The prediction endpoint accepts an image file under the multipart form field `image`.

Example response:

```json
{
  "predicted_class": "happy"
}
```

For complete request parameters, response formats and error handling, see [API Documentation](api-documentation.md).

## 6. Deployment Architecture

The frontend and backend are deployed as independent applications on Vercel.

```mermaid
flowchart LR
    subgraph V["Vercel"]
        FE["Frontend Deployment<br/>React Application"]
        BE["Backend Deployment<br/>Flask API"]
    end

    USER["User Browser"] --> FE
    FE -->|"HTTP Request"| BE
    BE -->|"JSON Response"| FE
```

This separation allows the frontend interface and backend inference service to be developed and maintained independently.

The frontend requires the backend deployment to be accessible for prediction requests.

## 7. Design Considerations

### Separation of Concerns

The frontend is responsible for presentation and user interaction, while the backend manages image processing and model inference.

### Independent Deployment

Separate deployments allow changes to the user interface without requiring changes to the machine learning inference service, provided their API contract remains compatible.

### API-Based Communication

HTTP communication provides a clear integration boundary between the React application and the Flask service.

### Model Reusability

The trained model is loaded by the backend and exposed through an API, allowing the frontend to access inference functionality without implementing machine learning operations in the browser.

## 8. Current Architectural Limitations

- The prediction service currently supports two mapped emotion categories.
- The API returns a predicted class label without an explicit confidence score.
- Prediction requests depend on backend availability.
- The current implementation enables CORS globally; production deployment should restrict allowed origins to trusted frontend domains.
- Image size and upload limits should be enforced to improve resource management.
- The model's generalisation performance depends on its training data and evaluation results.

## 9. Related Documentation

- [API Documentation](api-documentation.md)
- [Dataset and Preprocessing](dataset-and-preprocessing.md)
- [Model Training](model-training.md)
- [Model Evaluation](model-evaluation.md)

## 10. Related Repositories

- [EmoTrackR Frontend](https://github.com/sarahib37/EmoTrackR)
- [EmoTrackR Backend](https://github.com/sarahib37/EmoTrackR-backend)
- [Live Application](https://emo-track-r.vercel.app/)
