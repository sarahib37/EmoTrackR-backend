# EmoTrackR – Dataset and Preprocessing

## 1. Overview

EmoTrackR uses image-based facial emotion classification to identify two emotion categories: Happy and Sad.

The backend uses OpenCV and NumPy to transform uploaded images into numerical arrays suitable for inference using a trained TensorFlow/Keras classification model.

This document describes the image preprocessing pipeline and the dataset information required to understand the model's development.

## 2. Dataset Description

The dataset used to train the emotion classification model should be documented here with its original source and composition.

### Emotion Categories

The current inference implementation maps model outputs into two categories:

| Class index | Emotion |
|---|---|
| 0 | Happy |
| 1 | Sad |

The class mapping should remain consistent between the model's training label encoding and the backend inference implementation.

## 3. Image Preprocessing

Image preprocessing transforms raw image data into a consistent numerical representation before model inference.

The current backend implementation applies the following operations.

### 3.1 Image Decoding

Uploaded image files are decoded using OpenCV.

The decoded image is converted into a numerical array that can be processed using NumPy.

### 3.2 Image Resizing

Images are resized to a fixed resolution of:

```text
256 × 256 pixels
```

Standardising image dimensions ensures that incoming images conform to the expected spatial dimensions of the model input.

### 3.3 Pixel Normalization

The image array is converted to a floating-point representation and normalized by dividing pixel values by 255.

The normalization operation is:

\[
X_{\text{normalized}} = \frac{X}{255.0}
\]

This transforms the original pixel intensity range from 0–255 to approximately 0–1.

### 3.4 Batch Dimension

A batch dimension is added to the processed image before inference.

This ensures that the input follows the batched tensor structure expected by the TensorFlow/Keras prediction interface.

### 3.5 Model Input

The resulting numerical array is passed to the loaded TensorFlow/Keras model for classification.

## 4. Preprocessing Pipeline

```mermaid
flowchart TD
    A[Uploaded Facial Image] --> B[OpenCV Image Decoding]
    B --> C[Resize to 256 × 256]
    C --> D[Convert to Floating Point]
    D --> E[Normalize Pixel Values]
    E --> F[Add Batch Dimension]
    F --> G[TensorFlow Model Input]
    G --> H[Emotion Classification]
```

## 5. Dataset Splitting

The original dataset partitioning strategy should be documented here.

The following information needs verification:

- Training set proportion.
- Validation set proportion.
- Testing set proportion.
- Whether splitting was stratified.
- Whether a random seed was specified.

Keeping validation and test data separate from training data is important for assessing model generalisation and reducing evaluation bias.

## 6. Data Quality Considerations

Image-based classification systems can be affected by:

- Poor image resolution.
- Inconsistent lighting.
- Image noise.
- Occluded facial features.
- Incorrect or inconsistent labels.
- Differences between training images and real-world uploaded images.

These factors should be considered when interpreting model predictions and evaluating performance.

## 7. Limitations

- The current classification implementation supports two mapped emotion categories.
- Resizing images to a common resolution does not eliminate differences in lighting, image quality or facial positioning.
- Facial expression classification does not establish a person's actual internal emotional state.

## 8. Related Documentation

- [System Architecture](architecture.md)
- [API Documentation](api-documentation.md)
- [Model Training](model-training.md)
- [Model Evaluation](model-evaluation.md)
