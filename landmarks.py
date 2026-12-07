import cv2
import mediapipe as mp
import numpy as np

# Initialize facial landmark detection
mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Initialize drawing utilities
mp_drawing = mp.solutions.drawing_utils

# Initialize webcam
cap = cv2.VideoCapture(0)

# Main processing loop
while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    # Mirror the webcam image
    frame = cv2.flip(frame, 1)

    # Convert BGR to RGB
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Process facial landmarks
    results = face_mesh.process(rgb_frame)

    # Draw facial mesh if a face is detected
    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:

            mp_drawing.draw_landmarks(
                image=frame,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_TESSELATION
            )

    # Display webcam image
    cv2.imshow("Jessica Cuts Hair - Facial Landmarks", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
face_mesh.close()
cv2.destroyAllWindows()(0)