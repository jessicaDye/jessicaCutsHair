# Ranked hairstyle recommendations by face shape and length

hairstyles = {
    "Oval": {
        "Short": [
            "Textured crop",
            "Side part",
            "Textured fringe"
        ],
        "Long": [
            "Curtain bangs",
            "Side-swept bangs",
            "Face-framing layers"
        ]
    },
    "Oblong": {
        "Short": [
            "Side-swept fringe",
            "French crop",
            "Classic Caesar"
        ],
        "Long": [
            "Layers with curtain bangs",
            "Side-swept bangs",
            "Voluminous layers"
        ]
    }
}
def recommend_hair(face_shape, hair_length):

    # Retrieve ranked hairstyle recommendations
    return hairstyles.get(face_shape, {}).get(hair_length, [])

if __name__ == "__main__":

    results = recommend_hair("Oval", "Long")

    for i, style in enumerate(results, start=1):
        print(f"{i}. {style}")