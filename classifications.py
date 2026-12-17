def classify_face(face_ratio, forehead_ratio, jaw_ratio):

    # Calculate difference between forehead and jaw widths
    width_difference = abs(forehead_ratio - jaw_ratio)
    # Determine whether the forehead or jaw is wider
    forehead_jaw_difference = forehead_ratio - jaw_ratio

    # Determine how much wider the cheekbone region is
    cheekbone_prominence = 1.0 - max(forehead_ratio, jaw_ratio)

    # Heart-shaped face
    if forehead_jaw_difference >= 0.15 and jaw_ratio <= 0.80:
        return "Heart"

    # Diamond-shaped face
    elif cheekbone_prominence >= 0.28 and width_difference <= 0.10:
        return "Diamond"
    
    # Oval face
    elif 1.30 <= face_ratio <= 1.50 and width_difference <= 0.10:
        return "Oval"

    # Oblong face
    elif face_ratio > 1.50 and width_difference <= 0.10:
        return "Oblong"
    # Round face
    elif face_ratio <= 1.20 and jaw_ratio < 0.85:
        return "Round"
    # Square face
    elif face_ratio <= 1.20 and jaw_ratio >= 0.85:
        return "Square"

    return "Unclassified"

# Test classification algorithm
if __name__ == "__main__":
    print("Expected Oval:", classify_face(1.390, 0.776, 0.750))
    print("Expected Oblong:", classify_face(1.650, 0.850, 0.820))
    print("Expected Round:", classify_face(1.100, 0.800, 0.790))
    print("Expected Square:", classify_face(1.150, 0.920, 0.910))
    print("Expected Heart:", classify_face(1.350, 0.950, 0.700))
    print("Expected Diamond:", classify_face(1.400, 0.700, 0.680))