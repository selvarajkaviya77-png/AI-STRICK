# 🤖 AI STRICK – AI-Based Smart Object Detection System

## 📌 Project Overview

AI STRICK is an Artificial Intelligence-based object detection project designed to identify objects in real time using a camera.

The system uses YOLOv8 and OpenCV to detect objects from a live webcam feed. It also uses a Text-to-Speech engine to announce detected objects through audio.

The main goal of this project is to explore AI-powered visual assistance and smart detection technology.

## ✨ Features

- Real-time object detection using YOLOv8.
- Live camera access using OpenCV.
- Automatic voice announcement of detected objects.
- Displays bounding boxes around detected objects.
- Saves screenshots of detected scenes.
- Supports webcam selection automatically.
- Simple keyboard controls.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenCV | Camera access and image processing |
| YOLOv8 | AI object detection |
| PyTorch | Deep learning framework used by YOLO |
| pyttsx3 | Text-to-Speech conversion |
| Webcam | Real-time image input |

## 📂 Project Structure

```text
AI-STRICK/
│
├── ai_stick_demo.py
├── yolov8n.pt
├── INTRODUCTION.txt
├── class Proposition.txt
└── README.md
```

## 💻 Requirements

You need:

- Python 3.10 or newer
- Webcam or USB camera
- Internet connection for initial package installation
- Windows, Mac or Linux

## 🚀 Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/selvarajkaviya77-png/AI-STRICK.git
```

### Step 2: Open the Project Folder

```bash
cd AI-STRICK
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### Step 5: Install Required Libraries

```bash
pip install opencv-python ultralytics pyttsx3
```

## ▶️ Run the Project

Execute the following command:

```bash
python ai_stick_demo.py
```

The webcam will open automatically.

The AI model will detect objects and announce their names through voice output.

## 🎮 Keyboard Controls

| Key | Function |
|---|---|
| `S` | Save screenshot |
| `Q` | Quit the application |

Screenshots are automatically saved in the project directory.

## ⚙️ Working Principle

1. The webcam captures live video.
2. OpenCV processes the camera frames.
3. YOLOv8 identifies objects in the video.
4. Bounding boxes are displayed around detected objects.
5. The Text-to-Speech engine announces detected object names.
6. Users can save screenshots whenever required.

## 🔮 Future Enhancements

- Integration with Raspberry Pi.
- Smart stick hardware integration.
- Ultrasonic obstacle detection.
- Voice-based navigation assistance.
- GPS-based location tracking.
- Emergency alert system.
- Mobile application integration.
- Improved real-time detection accuracy.

## 🎯 Project Applications

- AI-powered visual assistance.
- Smart object recognition.
- Assistive technology research.
- Computer vision applications.
- Smart security and monitoring concepts.

## 👩‍💻 Author

**Kaviya**

GitHub: https://github.com/selvarajkaviya77-png

## 📜 License

This project is developed for educational and learning purposes.

---

⭐ If you find this project interesting, consider giving this repository a star!

**Thank you for visiting AI STRICK!** 🤖
