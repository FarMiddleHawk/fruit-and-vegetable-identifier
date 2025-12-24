# Lesson 4: Building the "Brain" of the Model

You have an amazing dataset with **30 different plants**! That is a fantastic start. Now, let's write the code to learn from it.

---

## STAGE 5: First Model (Simple & Small)

We will break this into 3 steps:
1.  **Loading**: Getting images from your hard drive into Python.
2.  **Building**: Constructing the CNN (the "sunglasses" layers).
3.  **Training**: The actual learning process.

### Step 1: Loading & Preprocessing
Computers can't see "images". They only see numbers.
*   **Resizing**: We make all images the same size (e.g., 150x150 pixels). If one is big and one is small, the math breaks.
*   **Normalization**: Pixel colors are 0 to 255. We divide by 255 to make them 0 to 1.
    *   *Why?* Neural networks are bad at math with big numbers (like 255). They love small numbers (like 0.5). It helps them learn faster.

### Step 2: Building the CNN (Convolutional Neural Network)
We will use 3 main types of layers:

1.  **Conv2D (Convolution)**: This is the feature detector.
    *   It slides a small window (filter) over the image to find edges, corners, or textures.
2.  **MaxPooling2D**: This shrinks the image.
    *   *Why?* It focuses on the *most important* part (the "Max" value) and throws away the empty background. It reduces the amount of math the computer has to do.
3.  **Dense**: The final decision maker.
    *   After the Conv layers find features (leaves, stems), the Dense layer says "Okay, based on these features, it's a **Corn** plant."

### Step 3: Compiling & Training
*   **Optimizer (Adam)**: The teacher. It corrects the model when it makes a mistake.
*   **Loss Function**: The score of how "wrong" the model is. We want this to be 0.
*   **Epochs**: How many times the model sees the *entire* dataset.
    *   1 Epoch = Studying the textbook once.
    *   10 Epochs = Studying the textbook 10 times.

---

### **Action Item:**
I have created a script called `train_model.py`.
This script is commented line-by-line so you can read it like English.

**Run the script now** to start training:
```bash
python train_model.py
```
*Note: This might take a few minutes! Watch the "accuracy" number go up.*
