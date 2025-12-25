# 🌿 DIY Plant Identifier: A Beginner's Guide to Computer Vision

Welcome! This repository is a complete, hands-on course that will teach you how to build an Artificial Intelligence capable of recognizing plants (or anything else!) from your own photos.

We use **Python** and **TensorFlow/Keras** to build a **Convolutional Neural Network (CNN)**—the same technology used in self-driving cars and medical imaging.

---

## 🚀 Quick Start

I have included a dummy dataset and a test image so you can run the code immediately to verify your environment is set up correctly.

1.  **Install Dependencies**
    Open your terminal/command prompt and run:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Train the Model**
    Run the training script. *Note: The current dataset contains random noise for testing purposes. The model won't learn anything real yet!*
    ```bash
    python train_model.py
    ```
    You will see the "Accuracy" numbers change as the computer "learns".

3.  **Test the Prediction**
    I have included a real photo of a **Monstera** plant named `test_image.jpg`. Let's see what the model thinks (remember, it will guess randomly since it was trained on noise):
    ```bash
    python predict.py
    ```

---

## 🧠 Machine Learning Tutorial

This isn't just code; it's a lesson on how computers learn.

### Lesson 1: How Machines "See"

To a computer, an image is just a grid of numbers (pixels).
*   **0** = Black
*   **255** = White
*   **RGB** = Three grids (Red, Green, Blue) stacked together.

We can't just say "If pixel (10,10) is green, it's a leaf" because the leaf might be in a different spot in the next photo. Instead, we use a **Convolutional Neural Network (CNN)**.

#### The "Sunglasses" Analogy (CNNs)
Imagine looking at the world through different magical sunglasses:
1.  **Layer 1 (Edge Detectors)**: These glasses only show you **lines**. Vertical lines, horizontal lines.
2.  **Layer 2 (Shape Detectors)**: These glasses combine lines to see **shapes**. Circles, squares, corners.
3.  **Layer 3 (Object Detectors)**: These glasses combine shapes to see **objects**. "Leaf shape", "Petal shape".

Our code builds these layers mathematically!

---

### Lesson 2: The Code (`train_model.py`)

Here is what's happening under the hood:

#### 1. The Detective (`Conv2D`)
```python
Conv2D(32, (3, 3), activation='relu')
```
This creates 32 different "filters" (like the sunglasses). It slides a 3x3 window over your image scanning for features.

#### 2. The Shrinker (`MaxPooling2D`)
```python
MaxPooling2D(2, 2)
```
This takes a 2x2 square of pixels and keeps only the **loudest** (biggest) number. It reduces the image size by half, keeping only the important features. This makes the model faster and less prone to memorizing exact pixel locations.

#### 3. The Brain (`Dense`)
```python
Flatten()
Dense(512, activation='relu')
```
After finding all features (lines, shapes), we flatten them into a long list and feed them into a "Dense" layer. This is a standard neural network that "thinks" about the features.

#### 4. The Teacher (`Dropout`)
```python
Dropout(0.5)
```
This randomly turns off 50% of the neurons during training. This forces the AI not to rely on any single neuron, making it smarter (prevents "overfitting").

---

### Lesson 3: The Data

The most important part of AI is **Data**. The model is only as good as the examples you show it.

The code expects a folder structure like this:
```
dataset/
    Train_Set_Folder/
        Rose/
            rose1.jpg
            rose2.jpg
        Daisy/
            daisy1.jpg
            daisy2.jpg
```

**`ImageDataGenerator`** in our code automatically:
1.  Finds these folders.
2.  Uses the folder name ("Rose") as the label.
3.  Resizes images to 150x150.
4.  Normalizes pixels (divides by 255) so the math is easier.

---

## 🛠 How to Make It YOURS

Now that you've verified the code works, let's build a **REAL** plant identifier.

1.  **Clear the Dummy Data**:
    Go to `dataset/Train_Set_Folder/` and delete the `class_a` and `class_b` folders.

2.  **Collect Photos**:
    *   Take 50+ photos of a plant (e.g., a Rose).
    *   Take 50+ photos of another plant (e.g., a Cactus).
    *   *Tip: Try to get different angles and lighting!*

3.  **Organize**:
    Create folders for your plants:
    *   `dataset/Train_Set_Folder/Rose/`
    *   `dataset/Train_Set_Folder/Cactus/`
    Put your photos inside.

4.  **Retrain**:
    Run `python train_model.py` again. It will now learn from *your* photos.

5.  **Predict**:
    Find a new photo of a Rose, save it as `test_image.jpg`, and run `python predict.py`.

---

## 📚 Advanced Concepts

*   **Epochs**: One loop through the entire dataset. More isn't always better (it might memorize the answers).
*   **Batch Size**: How many images the AI studies at once before updating its brain.
*   **Validation Split**: We hide 20% of images from the AI during training and use them as a "Test Exam" to see how well it's actually learning.

Happy Coding! 🌿🤖
