import cv2

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Could not connect to the camera.")
    exit()
else:
    print("SUCCESS: Camera initialized.")

# ... rest of your code ...