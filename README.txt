# Hand Proximity Alert System

A real-time hand tracking prototype built using Python and OpenCV.  
It detects the user's hand using classical computer vision (no MediaPipe, no pose models)  
and triggers visual alerts when the hand enters a virtual danger zone.

---

## 🎯 Features

### ✔ Real-time webcam tracking (CPU only)  
### ✔ Hand detection using:
- Skin color segmentation (HSV)
- Contours and convex hull
- Largest contour filtering
- Centroid tracking

### ✔ Virtual "danger zone" drawn on screen  
A box on the right acts as a virtual object / boundary.

### ✔ Distance-based interaction states
- **SAFE** – Hand far from the boundary  
- **WARNING** – Hand approaching  
- **DANGER** – Hand touching the boundary  
- Displays **"DANGER DANGER"** on contact

### ✔ Visual overlays
- Current state (SAFE / WARNING / DANGER)
- Hand centroid marker
- FPS counter

---

## 🛠️ Technologies Used
- Python 3
- OpenCV
- NumPy

(No external pose detection frameworks used.)

---

## 🚀 How to Run

Install dependencies:
pip install opencv-python numpy


Run prototype:
python hand_proximity_alert.py


Press **q** to quit  
(or **Ctrl + C** in the terminal)

---

## 📁 Files Included
- `hand_proximity_alert.py` – Main program  
- `README.md` – Project documentation

---

## 📘 Purpose

This system demonstrates basic human–computer interaction using classical computer vision,
without relying on heavy ML models.

It can be extended for:
- Touchless interfaces  
- Gesture-based interactions  
- AR/VR prototypes  
- Safety boundary detection in robotics  

---

## 📄 License & Copyright

© 2025 Samartha Rama.  
This project is released for educational and portfolio demonstration purposes.  
You may view, copy, or reference the code,  
but redistribution or commercial use requires permission from the author.
