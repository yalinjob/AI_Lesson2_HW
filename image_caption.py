import os
import sys
from google import genai
from google.genai import types


def guess_mime_type(path: str) -> str:
    p = path.lower()
    if p.endswith(".png"):
        return "image/png"
    if p.endswith(".webp"):
        return "image/webp"
    # default
    return "image/jpeg"


def main():
    if len(sys.argv) < 2:
        print("Usage: python image_caption.py path/to/image.jpg")
        return

    image_path = sys.argv[1]
    if not os.path.exists(image_path):
        print(f"File not found: {image_path}")
        return



    client = genai.Client(api_key="AIzaSyBOvxQjkwgIDaFcVPhs9AjjlZSQKI6M8Og")

    with open(image_path, "rb") as f:
        image_bytes = f.read()

    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type=guess_mime_type(image_path),
    )

    prompt = "Write a descriptive caption for this image (1-2 sentences)."

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=[image_part, prompt],
    )

    print("\n--- Caption ---")
    print(response.text)


if __name__ == "__main__":
    main()
