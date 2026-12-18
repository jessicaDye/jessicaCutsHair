import cv2
import numpy as np

# Blend transparent hairstyle onto an image
def blend_hair(frame, hair, x, y):

    h, w = hair.shape[:2]
    frame_h, frame_w = frame.shape[:2]

    # Calculate visible boundaries
    x1 = max(0, x)
    y1 = max(0, y)
    x2 = min(frame_w, x + w)
    y2 = min(frame_h, y + h)

    # Check whether hairstyle is outside the frame
    if x1 >= x2 or y1 >= y2:
        return frame

    # Crop hairstyle to visible region
    hair = hair[
        y1 - y:y2 - y,
        x1 - x:x2 - x
    ]

    # Extract color and alpha channels
    hair_bgr = hair[:, :, :3]
    alpha = hair[:, :, 3] / 255.0
    alpha = alpha[:, :, np.newaxis]

    # Extract region of interest
    roi = frame[y1:y2, x1:x2]

    # Blend hairstyle with underlying image
    blended = alpha * hair_bgr + (1 - alpha) * roi

    frame[y1:y2, x1:x2] = blended.astype(np.uint8)

    return frame


# Scale and position hairstyle using facial landmarks
def position_hair(frame, hair, face_width,
                  face_length, forehead_x, forehead_y):

    # Scale hairstyle relative to facial width
    target_width = max(1, int(face_width * 1.8))

    # Preserve original hairstyle aspect ratio
    aspect_ratio = hair.shape[0] / hair.shape[1]
    target_height = max(1, int(target_width * aspect_ratio))

    # Resize hairstyle
    resized_hair = cv2.resize(
        hair,
        (target_width, target_height)
    )

    # Center hairstyle horizontally
    x = int(forehead_x - target_width / 2)

    # Position hairstyle above forehead
    y = int(forehead_y - face_length * 0.35)

    # Apply hairstyle overlay
    return blend_hair(frame, resized_hair, x, y)


# Test alpha blending on a plain background
if __name__ == "__main__":

    # Load hairstyle with transparency preserved
    hair = cv2.imread(
        "assets/hairstyles/sideSweptBangs.png",
        cv2.IMREAD_UNCHANGED
    )

    # Verify image properties
    if hair is None:
        print("Image failed to load")
        raise SystemExit(1)

    print("Image dimensions:", hair.shape)

    if hair.ndim == 3 and hair.shape[2] == 4:
        print("Alpha channel detected")
        print("Alpha range:",
              hair[:, :, 3].min(),
              hair[:, :, 3].max())
    else:
        print("No alpha channel detected")
        raise SystemExit(1)

    # Create a light gray background
    background = np.full(
        (900, 900, 3),
        200,
        dtype=np.uint8
    )

    # Resize hairstyle for testing
    resized_hair = cv2.resize(hair, (349, 400))

    # Apply hairstyle overlay
    result = blend_hair(
        background,
        resized_hair,
        275,
        100
    )

    # Display test result
    cv2.imshow("Hairstyle Overlay Test", result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()