import cv2
import mediapipe as mp
import numpy as np
import pygame

from proportions import distance
from classifications import classify_face
from recommendations import recommend_hair
from overlay import position_hair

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

# Initialize hairstyle preferences
hair_length = "Long"
style_index = 0

# Load transparent hairstyle assets
hairstyle_assets = {
    "Side-swept bangs": cv2.imread(
        "assets/hairstyles/sideSweptBangs.png",
        cv2.IMREAD_UNCHANGED
    ),
    "Curtain bangs": cv2.imread(
        "assets/hairstyles/curtainBangs.png",
        cv2.IMREAD_UNCHANGED
    )
}

# Initialize background music
pygame.mixer.init()
pygame.mixer.music.load("assets/music/throwback.mp3")
pygame.mixer.music.set_volume(0.3)
pygame.mixer.music.play(-1)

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

            # Obtain frame dimensions
            height, width, channels = frame.shape

            # Extract facial reference points
            forehead = face_landmarks.landmark[10]
            chin = face_landmarks.landmark[152]
            left_side = face_landmarks.landmark[234]
            right_side = face_landmarks.landmark[454]
            left_forehead = face_landmarks.landmark[103]
            right_forehead = face_landmarks.landmark[332]
            left_jaw = face_landmarks.landmark[172]
            right_jaw = face_landmarks.landmark[397]

            # Convert normalized coordinates to pixels
            left_forehead_x = left_forehead.x * width
            left_forehead_y = left_forehead.y * height

            right_forehead_x = right_forehead.x * width
            right_forehead_y = right_forehead.y * height

            forehead_x = forehead.x * width
            forehead_y = forehead.y * height

            chin_x = chin.x * width
            chin_y = chin.y * height

            left_x = left_side.x * width
            left_y = left_side.y * height

            right_x = right_side.x * width
            right_y = right_side.y * height

            left_jaw_x = left_jaw.x * width
            left_jaw_y = left_jaw.y * height

            right_jaw_x = right_jaw.x * width
            right_jaw_y = right_jaw.y * height

            # Calculate facial length
            face_length = distance(
                forehead_x, forehead_y,
                chin_x, chin_y
            )

            # Calculate facial width
            face_width = distance(
                left_x, left_y,
                right_x, right_y
            )

            # Calculate forehead width
            forehead_width = distance(
                left_forehead_x, left_forehead_y,
                right_forehead_x, right_forehead_y
            )

            # Calculate jaw width
            jaw_width = distance(
                left_jaw_x, left_jaw_y,
                right_jaw_x, right_jaw_y
            )

            # Calculate and display the face ratio
            if face_width > 0:
                face_ratio = face_length / face_width
                forehead_ratio = forehead_width / face_width
                jaw_ratio = jaw_width / face_width

                # Classify facial shape
                face_shape = classify_face(
                    face_ratio,
                    forehead_ratio,
                    jaw_ratio
                )

                # Retrieve ranked hairstyle recommendations
                recommended_styles = recommend_hair(
                    face_shape,
                    hair_length
                )

                if recommended_styles:
                    style_index = style_index % len(recommended_styles)
                    current_style = recommended_styles[style_index]
                else:
                    current_style = "No recommendation available"

                # Select hairstyle asset based on recommendation
                hair_image = hairstyle_assets.get(current_style)

                # Apply virtual hairstyle if a valid asset is available
                if (
                    hair_image is not None
                    and hair_image.ndim == 3
                    and hair_image.shape[2] == 4
                ):
                    frame = position_hair(
                        frame,
                        hair_image,
                        face_width,
                        face_length,
                        forehead_x,
                        forehead_y
                    )

                # Display face ratio
                cv2.putText(
                    frame,
                    f"Face Ratio: {face_ratio:.3f}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

                # Display forehead ratio
                cv2.putText(
                    frame,
                    f"Forehead Ratio: {forehead_ratio:.3f}",
                    (20, 75),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 165, 255),
                    2
                )

                # Display jaw ratio
                cv2.putText(
                    frame,
                    f"Jaw Ratio: {jaw_ratio:.3f}",
                    (20, 110),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 0, 255),
                    2
                )

                # Display facial shape classification
                cv2.putText(
                    frame,
                    f"Face Shape: {face_shape}",
                    (20, 145),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 255),
                    2
                )

                # Display selected hair length
                cv2.putText(
                    frame,
                    f"Hair Length: {hair_length}",
                    (20, 180),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 255),
                    2
                )

                # Display recommended hairstyle
                cv2.putText(
                    frame,
                    f"Recommended: {current_style}",
                    (20, 215),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (255, 255, 0),
                    2
                )

            # Draw facial mesh
            mp_drawing.draw_landmarks(
                image=frame,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_TESSELATION
            )

            # Draw facial length
            cv2.line(
                frame,
                (int(forehead_x), int(forehead_y)),
                (int(chin_x), int(chin_y)),
                (0, 255, 0),
                2
            )

            # Draw facial width
            cv2.line(
                frame,
                (int(left_x), int(left_y)),
                (int(right_x), int(right_y)),
                (255, 0, 0),
                2
            )

            # Draw forehead width
            cv2.line(
                frame,
                (int(left_forehead_x), int(left_forehead_y)),
                (int(right_forehead_x), int(right_forehead_y)),
                (0, 165, 255),
                2
            )

            # Draw jaw width
            cv2.line(
                frame,
                (int(left_jaw_x), int(left_jaw_y)),
                (int(right_jaw_x), int(right_jaw_y)),
                (255, 0, 255),
                2
            )

    # Display webcam image
    cv2.imshow("Jessica Cuts Hair - Facial Landmarks", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
cap.release()
face_mesh.close()
cv2.destroyAllWindows()

# Stop background music
pygame.mixer.music.stop()
pygame.mixer.quit()