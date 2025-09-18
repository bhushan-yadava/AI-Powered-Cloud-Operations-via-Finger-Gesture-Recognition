import cv2
import requests
from cvzone.HandTrackingModule import HandDetector

# Flask server endpoint (your app.py must be running)
SERVER_URL = "http://127.0.0.1:5000/gesture"

# Initialize webcam & hand detector
cap = cv2.VideoCapture(0)
detector = HandDetector(detectionCon=0.8, maxHands=1)

while True:
    success, frame = cap.read()
    if not success:
        break

    # Detect hands
    hands, frame = detector.findHands(frame)

    gesture = None
    if hands:
        hand = hands[0]  # first hand detected
        fingers = detector.fingersUp(hand)

        # Map finger patterns to gestures
        if fingers == [0, 1, 0, 0, 0]:       # Index finger up
            gesture = "start_instance"
        elif fingers == [0, 1, 1, 0, 0]:     # Index + Middle
            gesture = "stop_instance"
        elif fingers == [1, 1, 1, 1, 1]:     # All fingers up
            gesture = "list_instances"

        # If a gesture is detected, send to server
        if gesture:
            try:
                response = requests.post(SERVER_URL, json={"gesture": gesture})
                print(f"Sent gesture: {gesture}, Server response: {response.text}")
            except Exception as e:
                print("Error sending request:", e)

    cv2.imshow("Gesture Control - Cloud Ops", frame)

    # Exit on pressing 'q'
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
