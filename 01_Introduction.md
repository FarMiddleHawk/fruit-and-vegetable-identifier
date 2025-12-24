# Lesson 1: The Big Picture & Basics

Welcome to your AI journey! Today, we don't just write code; we learn *how machines think*.

---

## STAGE 1: The Big Picture

### 1. What is a Plant Identifier Model?
Imagine showing a picture of a leaf to a botanist (a plant expert). They look at the shape, the veins, and the color, and tell you, *"This is a Rose."*

A **Plant Identifier Model** is an AI program that acts like that botanist. You feed it an image, and it gives you the plant's name.

### 2. Difference: Rules vs. Machine Learning
*   **Rules-Based (Old Way)**: You have to program every rule manually.
    *   *If leaf is green AND has sharp edges AND represents a circle -> It might be a Rose.*
    *   *Problem*: There are too many shapes! It's impossible to write rules for every single plant.
*   **Machine Learning (New Way)**: You don't write rules. You show examples.
    *   *You*: "Here are 100 photos of Roses. Here are 100 photos of Tulips."
    *   *AI*: "Got it. I figured out the differences myself."

### 3. Image Classification
This is the specific task of assigning a label (name) to an image.
*   **Input**: An image (pixels).
*   **Output**: A label (e.g., "Rose", "Daisy").

---

## STAGE 2: Basics You Must Know

### 1. What is Machine Learning (ML)?
Machine Learning is teaching computers to learn from data instead of being explicitly programmed.
*   **Analogy**: It's like teaching a child to ride a bike. You don't explain the physics of gravity; you just let them practice until they get it.

### 2. What is Deep Learning?
Deep Learning is a specific type of ML inspired by the human brain. It uses "Neural Networks" to learn really complex patterns (like identifying faces or plants).

### 3. Neural Networks (The Brain Analogy)
Your brain has billions of tiny cells called **neurons**.
*   When you see a dog, some neurons light up (fire).
*   These neurons pass messages to other neurons.
*   Finally, your brain says "Dog!"

An **Artificial Neural Network** copies this. It has layers of "math neurons" that pass numbers to each other to reach a decision.

### 4. What is a CNN (Convolutional Neural Network)?
A CNN is a special Neural Network designed just for images.
**The Sunglasses Analogy**:
*   Imagine you have special sunglasses.
    *   One pair only sees **lines**.
    *   Another pair only sees **circles**.
    *   Another pair only sees **colors**.
*   A CNN stacks these "sunglasses" (filters) on top of each other.
    *   **Layer 1** sees lines and edges.
    *   **Layer 2** connects lines to make shapes (squares, circles).
    *   **Layer 3** connects shapes to make objects (leaves, petals).
    *   **Final Layer** says: "That's a Sunflower!"

### 5. Dataset, Labels, and Classes
*   **Dataset**: The collection of all the images you will use to teach the AI.
*   **Classes**: The categories you want to recognize. (e.g., "Rose", "Sunflower", "Tulip" = 3 classes).
*   **Labels**: The correct answer for each image. (e.g., for `image_01.jpg`, the label is "Rose").
