
import cv2

# Step 1: Load Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Check if Haar Cascade loaded successfully
if face_cascade.empty():
    print("Error: Face detection model not loaded!")
    exit()

# Step 2: Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Could not open webcam!")
    exit()

print("Face Detection Started!")
print("Press Q to exit.")

try:
    while True:

        # Step 3: Capture video frame
        ret, image = camera.read()

        if not ret:
            print("Error: Could not capture frame!")
            break

        # Step 4: Convert image to grayscale
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Improve image contrast
        gray = cv2.equalizeHist(gray)

        # Step 5: Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=6,
            minSize=(60, 60)
        )

        # Step 6: Draw rectangles around faces
        for (x, y, w, h) in faces:
            cv2.rectangle(
                image,
                (x, y),
                (x + w, y + h),
                (255, 0, 0),
                2
            )

            cv2.putText(
                image,
                "Face Detected",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 0, 0),
                2
            )

        # Step 7: Display total face count
        cv2.putText(
            image,
            f"Faces: {len(faces)}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        # Step 8: Display webcam
        cv2.imshow("Face Detection Project", image)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:
    # Step 9: Release camera and close windows
    camera.release()
    cv2.destroyAllWindows()
    print("Face Detection Stopped!")
