import cv2
import YOLO
import pyttsx3
import time

# -------------------------------
# 1. Initialize text-to-speech
# -------------------------------
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speech rate
engine.setProperty('volume', 1.0)  # Volume (0.0 to 1.0)

# -------------------------------
# 2. Open the webcam automatically
# -------------------------------
cap = None
for i in range(3):
    temp_cap = cv2.VideoCapture(i)
    if temp_cap.isOpened():
        print(f"Using camera index {i}")
        cap = temp_cap
        break

if cap is None or not cap.isOpened():
    print("ERROR: No camera found")
    exit()

# -------------------------------
# 3. Load YOLOv8 model
# -------------------------------
# Make sure you have ultralytics installed: pip install ultralytics
model = YOLO("yolov8n.pt")  # Use YOLOv8 nano model

# -------------------------------
# 4. Main loop
# -------------------------------
print("Press 's' to save screenshot | Press 'q' to quit")
screenshot_counter = 0
spoken_objects = set()  # To avoid repeating speech too fast

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # YOLO detection
    results = model(frame)[0]

    # Draw bounding boxes
    annotated_frame = results.plot()

    # Speak detected objects
    detected_names = [obj.name for obj in results.boxes]
    for name in detected_names:
        if name not in spoken_objects:
            engine.say(name)
            engine.runAndWait()
            spoken_objects.add(name)
    
    # Clear spoken objects every 3 seconds to repeat if still present
    if time.time() % 3 < 0.05:
        spoken_objects.clear()

    # Show frame
    cv2.imshow("AI Stick Demo", annotated_frame)

    # Keyboard actions
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    elif key == ord("s"):
        filename = f"screenshot_{screenshot_counter}.png"
        cv2.imwrite(filename, frame)
        print(f"Saved {filename}")
        screenshot_counter += 1

# -------------------------------
# 5. Cleanup
# -------------------------------
cap.release()
cv2.destroyAllWindows()
engine.stop()

