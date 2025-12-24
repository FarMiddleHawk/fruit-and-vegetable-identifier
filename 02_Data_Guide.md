# Lesson 2: creating Your Dataset (Crucial Step!)

A model is only as good as the data you feed it. As the saying goes: **"Garbage In, Garbage Out."**

---

## STAGE 3: Dataset Creation

### 1. Where to Get Images?
You have three main options:
1.  **Kaggle / Online Datasets**: The easiest way. Search for "Flower dataset" or "PlantVillage".
2.  **Take Your Own Photos**: The most fun! Go to a garden and take photos of specific plants.
3.  **Google Images**: You can download images, but be careful about copyright and "noisy" images (images that aren't actually plants).

### 2. How Many Images?
*   **Minimum**: ~50 images per plant class.
*   **Ideal**: ~100-500 images per plant class.
*   **Rule**: The more unique images you have, the better your AI learns.

### 3. Folder Structure (EXTREMELY IMPORTANT)
We need to organize our files so the code can read them easily. We will use the standard **"ImageFolder"** format.

**Example Structure for 3 types of plants:**
```
dataset/
├── rose/
│   ├── rose_01.jpg
│   ├── rose_02.jpg
│   └── ...
├── sunflower/
│   ├── sun_01.jpg
│   ├── sun_02.jpg
│   └── ...
└── daisy/
    ├── daisy_01.jpg
    ├── daisy_02.jpg
    └── ...
```

### 4. Image Quality Rules
1.  **Clear Subject**: The plant should be the main thing in the photo.
2.  **Varied Angles**: Take photos from the top, side, and close-up.
3.  **Different Backgrounds**: Don't take all photos on the same table. The AI might learn "Wood Table = Rose" instead of recognizing the flower!
4.  **Lighting**: Use day photos, shadow photos, and indoor photos.

### 5. Data Balance
**Important**: You need roughly the **same number of images** for each plant.
*   If you have 1000 Roses and only 10 Daisies, the AI will get lazy. It will just guess "Rose" every time and be right 99% of the time, but it will never learn what a Daisy looks like!

---

### **Action Item:**
I have created an empty `dataset` folder for you.
**Your Task**:
1.  Choose 3 plants you want to identify (e.g., Rose, Tulip, Sunflower).
2.  Create a folder for each inside `dataset/`.
3.  Put at least 20-50 images in each folder.
