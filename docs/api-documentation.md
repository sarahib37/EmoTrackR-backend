# EmoTrackR – API Documentation

## 1. Overview

EmoTrackR provides a Flask-based REST API that exposes facial emotion classification functionality to the React frontend.

The API accepts image uploads, processes the image using OpenCV and passes the resulting data to a trained TensorFlow/Keras model for emotion prediction.

**Production Base URL:**

https://emo-track-r-backend.vercel.app

**Backend Repository:**

https://github.com/sarahib37/EmoTrackR-backend

**Frontend Application:**

https://emo-track-r.vercel.app/

## 2. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks API availability and model loading status |
| POST | `/predict` | Accepts an image and returns an emotion prediction |

---

## 3. Health Check

### GET `/`

Checks whether the backend API is running and reports the model loading status.

**Example Request**

```bash
curl -X GET https://emo-track-r-backend.vercel.app/
```

**Example Response**

```json
{
  "status": "online",
  "message": "Emotion Recognition API is running",
  "model_loaded": true
}
```

**Response Fields**

| Field | Type | Description |
|---|---|---|
| status | String | API availability status |
| message | String | Informational API message |
| model_loaded | Boolean | Indicates whether the model loaded successfully |

---

## 4. Emotion Prediction

### POST `/predict`

Accepts a facial image and returns its predicted emotion category.

**Request URL**

```text
https://emo-track-r-backend.vercel.app/predict
```

**Content-Type**

```text
multipart/form-data
```

### Request Parameters

| Parameter | Type | Required | Description |
|---|---|---|---|
| image | File | Yes | Image submitted for emotion classification |

### Example Request Using cURL

```bash
curl -X POST \
  https://emo-track-r-backend.vercel.app/predict \
  -F "image=@face.jpg"
```

### Successful Response

```json
{
  "predicted_class": "happy"
}
```

Another possible classification result:

```json
{
  "predicted_class": "sad"
}
```

### Response Structure

| Field | Type | Description |
|---|---|---|
| predicted_class | String | Predicted emotion category |

The current implementation returns the predicted class label without a separate confidence score.

---

## 5. Error Handling

The API validates incoming image data before attempting model inference.

The following error conditions are handled in the current implementation:

| HTTP Status | Error Condition | Description |
|---|---|---|
| 400 | Missing image | No image file was included in the request |
| 400 | Invalid image | Uploaded image could not be decoded |

Example error response:

```json
{
  "error": "No image provided"
}
```

The exact error message depends on the validation condition.

---

## 6. Image Processing

Before classification, uploaded images pass through a preprocessing pipeline:

1. Image decoding using OpenCV.
2. Resizing to 256 × 256 pixels.
3. Conversion to floating-point numerical values.
4. Pixel normalization using division by 255.
5. Addition of a batch dimension.
6. Model inference using TensorFlow/Keras.

For further details, see [Dataset and Preprocessing](dataset-and-preprocessing.md).

---

## 7. Frontend Integration

The React frontend communicates with the prediction endpoint using HTTP requests.

An example integration using Axios:

```javascript
import axios from "axios";

const API_URL = "https://emo-track-r-backend.vercel.app";

export async function predictEmotion(imageFile) {
  const formData = new FormData();

  formData.append("image", imageFile);

  const response = await axios.post(
    `${API_URL}/predict`,
    formData
  );

  return response.data;
}
```

The returned JSON response can then be used to display the predicted emotion in the frontend.

**Note:** This is an illustrative integration example. The existing frontend implementation may use a different request structure or error-handling approach.

---

## 8. CORS Configuration

The backend uses Flask-CORS to support cross-origin communication between the independently deployed frontend and backend.

This allows the React application to send HTTP requests to the Flask API from a different origin.

For production security, allowed origins should be restricted to the intended frontend domain.

---

## 9. Testing the API

The prediction endpoint can be tested using:

- cURL
- Postman
- The EmoTrackR frontend application

### Example Testing Workflow

1. Confirm that the backend health-check endpoint responds.
2. Verify that the trained model has loaded successfully.
3. Submit an image to the `/predict` endpoint.
4. Confirm that the API returns a valid JSON response.
5. Test missing and invalid image inputs.
6. Verify that the frontend correctly handles the prediction response.

---

## 10. API Limitations

- Classification currently supports two mapped categories: happy and sad.
- The API does not currently expose prediction confidence scores.
- Image uploads must be decodable by OpenCV.
- Prediction requests depend on successful model loading and backend availability.
- Additional validation, upload-size restrictions and structured error handling would improve production robustness.

---

## 11. Related Documentation

- [System Architecture](architecture.md)
- [Dataset and Preprocessing](dataset-and-preprocessing.md)
- [Model Training](model-training.md)
- [Model Evaluation](model-evaluation.md)

---

## 12. Related Resources

- [Live EmoTrackR Application](https://emo-track-r.vercel.app/)
- [Backend Repository](https://github.com/sarahib37/EmoTrackR-backend)
- [Frontend Repository](https://github.com/sarahib37/EmoTrackR)
