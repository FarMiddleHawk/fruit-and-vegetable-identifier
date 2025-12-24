import tensorflow as tf
from tensorflow.keras.preprocessing import image
import numpy as np
import os

# --- CONFIGURE ---
# --- CONFIGURATION ---
IMAGE_NAME = 'test_image' # Name without extension
MODEL_PATH = 'my_plant_model.h5'
DATASET_PATH = 'dataset/Train_Set_Folder'

# --- 1. SETUP ---
# Find the image with any common extension
extensions = ['.jpg', '.jpeg', '.png', '.JPG', '.JPEG', '.PNG']
image_path = None

for ext in extensions:
    if os.path.exists(IMAGE_NAME + ext):
        image_path = IMAGE_NAME + ext
        break

if image_path is None:
    print(f"ERROR: I can't find '{IMAGE_NAME}.jpg' (or .jpeg/.png).")
    print("Please download a plant image and name it 'test_image'.")
    exit()

# We need the class names again to translate numbers [0, 1, 2] back to names ['corn', 'rose', etc]
class_names = sorted(os.listdir(DATASET_PATH))

# --- 2. LOAD MODEL ---
print("Loading the Brain...")
model = tf.keras.models.load_model(MODEL_PATH)

# --- 3. PREPARE IMAGE ---
print(f"Loading image: {image_path}")
# Load image and resize to 150x150 (must match training!)
img = image.load_img(image_path, target_size=(150, 150))

# Convert to numpy array (numbers)
img_array = image.img_to_array(img)

# Normalize (0-255 -> 0-1) - Just like in training!
img_array /= 255.0

# Add a "batch" dimension. 
# The model expects a LIST of images, even if it's just 1 image.
# Shape becomes (1, 150, 150, 3) instead of (150, 150, 3)
img_array = np.expand_dims(img_array, axis=0)

# --- 4. PREDICT ---
print("Thinking...")
predictions = model.predict(img_array)

# predictions is a list of probabilities, like [0.01, 0.98, 0.01]
# We want the index of the highest number
predicted_index = np.argmax(predictions)
predicted_class = class_names[predicted_index]
confidence = predictions[0][predicted_index]

# --- 5. RESULTS ---
print("\n" + "="*30)
print(f"I am {confidence*100:.2f}% sure this is:")
print(f"*** {predicted_class.upper()} ***")
print("="*30)
