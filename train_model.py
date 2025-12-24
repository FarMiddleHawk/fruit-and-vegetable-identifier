import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator
import os

# --- CONFIGURATION (The knobs we can turn) ---
DATASET_PATH = 'dataset/Train_Set_Folder'  # Where your images are
IMAGE_SIZE = (150, 150)                    # Resize all images to 150x150
BATCH_SIZE = 32                            # Process 32 images at a time
EPOCHS = 10                                # Study the data 10 times

print("Step 1: finding the dataset...")
if not os.path.exists(DATASET_PATH):
    print(f"ERROR: Can't find folder '{DATASET_PATH}'")
    exit()

print(f"dataset found at: {DATASET_PATH}")
classes = os.listdir(DATASET_PATH)
print(f"Found {len(classes)} types of plants: {classes[:5]} ...")

# --- STEP 1: LOAD & PREPROCESS DATA ---
# ImageDataGenerator handles loading, resizing, and scaling (0-1) automatically
datagen = ImageDataGenerator(
    rescale=1./255,          # Normalize pixel values (0-255 -> 0-1)
    validation_split=0.2     # Use 20% of images for testing (exams), 80% for training (studying)
)

print("\nLoading Training Data (80%)...")
train_generator = datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical', # We have many classes (not just 2)
    subset='training'
)

print("Loading Validation Data (20%)...")
validation_generator = datagen.flow_from_directory(
    DATASET_PATH,
    target_size=IMAGE_SIZE,
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    subset='validation'
)

# --- STEP 2: BUILD THE MODEL (The "Brain") ---
print("\nBuilding the Neural Network...")
model = Sequential([
    # Layer 1: The "Edge Detector"
    Conv2D(32, (3, 3), activation='relu', input_shape=(150, 150, 3)),
    MaxPooling2D(2, 2), # Shrink data by half

    # Layer 2: The "Shape Detector"
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),

    # Layer 3: The "Complex Feature Detector"
    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(2, 2),

    # Flatten: Turn 2D images into a 1D list of numbers
    Flatten(),

    # Dense Layer: The "Thinker"
    Dense(512, activation='relu'),
    Dropout(0.5), # Randomly turn off neurons to prevent memorizing (overfitting)

    # Output Layer: The "Decider"
    # It has as many neurons as you have plant classes
    Dense(len(classes), activation='softmax') 
])

# Retrieve the optimizer (Adam is a good default)
model.compile(loss='categorical_crossentropy',
              optimizer='adam',
              metrics=['accuracy'])

model.summary() # Print a table of the model structure

# --- STEP 3: TRAIN THE MODEL ---
print("\nStarting Training (This might take a while!)...")
history = model.fit(
    train_generator,
    epochs=EPOCHS,
    validation_data=validation_generator
)

print("\nTraining Complete!")

# --- STEP 4: SAVE THE MODEL ---
model.save('my_plant_model.h5')
print("Model saved as 'my_plant_model.h5'")
