# Lesson 3: Tools & Setup

Now that we understand the data, let's get our tools ready.

---

## STAGE 4: Tools & Setup

### 1. The Tools
*   **Python**: The programming language we use. It's the #1 language for AI.
*   **VS Code**: Your code editor (where you are right now!).
*   **Terminal**: The window where we run commands.

### 2. The Libraries (Our Power Tools)
We don't write AI from scratch (that would take years!). We use libraries:

1.  **TensorFlow / Keras**:
    *   *What it does*: The brain builder. It provides the "Layers" and "Neurons" we talked about.
    *   *Why we use it*: It's very beginner-friendly.
2.  **NumPy**:
    *   *What it does*: Math with big lists of numbers. Images are just big lists of numbers (pixels)!
3.  **OpenCV (cv2) / Pillow**:
    *   *What it does*: Image helper. It helps us load, resize, and fix images.
4.  **Matplotlib**:
    *   *What it does*: Theartist. It draws graphs so we can see how well our model is learning.

### 3. Setting Up
We will use a `virtual environment`.
*   **Why?**: It's like a separate toolbox for this specific project. If we break something here, it doesn't break your other projects.

### **Action Item:**
I have created a `requirements.txt` file for you.
To install these tools, run this command in your terminal:
```bash
pip install -r requirements.txt
```
