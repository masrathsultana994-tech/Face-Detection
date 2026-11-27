# Real-Time Face Detection Using Python and OpenCV

## Project Overview

This project is a real-time face detection application developed using Python and OpenCV. It uses the Haar Cascade Classifier to detect multiple human faces through a webcam and highlights them with rectangular bounding boxes.

The application also displays a face detection label and the total number of detected faces in real time.

## Features

- Real-time face detection using a webcam.
- Detects multiple faces simultaneously.
- Uses OpenCV Haar Cascade Classifier.
- Converts video frames into grayscale.
- Improves image contrast using histogram equalization.
- Highlights detected faces with blue rectangular bounding boxes.
- Displays a "Face Detected" label.
- Displays the total number of detected faces.
- Includes error handling for camera and model initialization.
- Press Q to exit the application.

## Technologies Used

- Python
- OpenCV
- Haar Cascade Classifier

## Project Structure

```text
Face-Detection/
│
├── main.py
├── haarcascade_frontalface_default.xml
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/masrathsultana994-tech/Face-Detection.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Face-Detection
```

### Step 3: Create a Virtual Environment

```bash
python3 -m venv .venv
```

### Step 4: Activate the Virtual Environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

### Step 5: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 6: Run the Project

```bash
python main.py
```

Make sure your webcam is connected and camera permission is enabled.

## How It Works

1. Loads the Haar Cascade face detection model provided by OpenCV.
2. Initializes the webcam.
3. Captures video frames continuously.
4. Converts each frame into grayscale.
5. Applies histogram equalization to improve image contrast.
6. Detects faces using the Haar Cascade Classifier.
7. Draws rectangular bounding boxes around detected faces.
8. Displays face labels and the total face count.
9. Continues until the user presses Q.

## How to Exit

Press the **Q** key on your keyboard to close the webcam window and stop the application.

## Future Improvements

- Improve face detection accuracy under different lighting conditions.
- Implement face recognition functionality.
- Develop a graphical user interface.
- Add face detection from uploaded images and video files.

## Author

Masrath Sultana

## License

This project is available for educational and learning purposes.