import cv2
import numpy as np

# Blend transparent hairstyle onto an image
def blend_hair(frame, hair, x, y):

    # Obtain hairstyle dimensions
    h, w = hair.shape[:2]

    # Extract color channels
    hair_bgr = hair[:, :, :3]

    # Normalize alpha channel
    alpha = hair[:, :, 3] / 255.0

    # Expand alpha to match color channels
    alpha = alpha[:, :, np.newaxis]

    # Extract region of interest
    roi = frame[y:y+h, x:x+w]

    # Blend hairstyle with underlying image
    blended = alpha * hair_bgr + (1 - alpha) * roi

    # Replace region with blended image
    frame[y:y+h, x:x+w] = blended.astype(np.uint8)

    return frame

# Load hairstyle with transparency preserved
hair = cv2.imread(
    "assets/hairstyles/sideSweptBangs.png",
    cv2.IMREAD_UNCHANGED
)

# Verify image properties
if hair is not None:
    print("Image dimensions:", hair.shape)

    if hair.ndim == 3 and hair.shape[2] == 4:
        print("Alpha channel detected")
        print("Alpha range:", hair[:, :, 3].min(), hair[:, :, 3].max())
    else:
        print("No alpha channel detected")
else:
    print("Image failed to load")