
# Real-Time Face Detection Using Python and OpenCV

## Project Overview
This project is a real-time face detection system developed using Python and OpenCV. It uses the Haar Cascade Classifier to detect human faces through a webcam and highlights detected faces with rectangular bounding boxes.

## Features
- Real-time face detection using a webcam.
- Uses OpenCV Haar Cascade Classifier.
- Converts video frames into grayscale for face detection.
- Draws rectangular boxes around detected faces.
- Allows users to exit the application by pressing the Q key.

## Technologies Used
- Python
- OpenCV
- Haar Cascade Classifier

## Project Structure

```text
Face-Detection/
│
├── face_detection.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Folder

```bash
cd Face-Detection
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Project

```bash
python face_detection.py
```

Make sure your webcam is connected and accessible.

## How It Works

1. Loads the Haar Cascade frontal face detection model.
2. Accesses the webcam using OpenCV.
3. Captures video frames continuously.
4. Converts each frame into grayscale.
5. Detects faces using the Haar Cascade Classifier.
6. Draws rectangular boxes around detected faces.
7. Displays the live video until the user presses Q.

## How to Exit
Press the Q key on your keyboard to close the application.

## Future Improvements
- Detect multiple faces more efficiently.
- Improve detection accuracy under different lighting conditions.
- Add face recognition functionality.
- Build a graphical user interface.

## Author
Masrath Sultana

## License
This project is open-source and available for educational purposes.
