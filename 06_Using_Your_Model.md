# Lesson 5: Using Your AI Magic

Congratulations! You have a trained "Brain" saved on your computer (`my_plant_model.h5`). Now, let's use it to identify plants!

---

## STAGE 7: Making It Practical (Testing)

### 1. How Prediction Works
1.  **Load the Brain**: We read the `.h5` file back into Python.
2.  **Load the Image**: We take a NEW image (one the model has never seen before).
3.  **Preprocess**: We have to do the **exact same thing** we did during training:
    *   Resize to 150x150.
    *   Divide pixel colors by 255.
4.  **Predict**: We pass the image to the model.
5.  **Interpret**: The model gives us a list of probabilities (e.g., `[0.1, 0.8, 0.1]`). We pick the highest one.

### 2. Overfitting (A common problem)
If you test your model on an image from the `dataset` folder, it will get it right. That's like asking a student a question exactly from the textbook.
**Real Test**: Go to Google Images and download a *new* picture of a Rose (or whatever plant you trained on).
If it gets *that* right, then your AI is truly smart!

---

### **Action Item:**
1.  **Download a new image** of one of your plants from Google.
2.  Save it as `test_image.jpg` inside the `plant_ai_course` folder.
3.  **Run the prediction script**:
    ```bash
    python predict.py
    ```
4.  The script will tell you what plant it thinks it is!
