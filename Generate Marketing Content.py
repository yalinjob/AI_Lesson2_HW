import os
from google import genai
from google.genai import types

def build_prompt(product_name: str, audience: str) -> str:
    return f"""
You are a marketing copywriter.

Product name: {product_name}
Target audience: {audience}

Generate:
1) A short product description (2-3 sentences).
2) Exactly 3 ad slogans (each max 8 words).

Return the answer in this exact format:
Description: <text>
Slogans:
1) <slogan>
2) <slogan>
3) <slogan>
""".strip()

def main():


    client = genai.Client(api_key="AIzaSyBOvxQjkwgIDaFcVPhs9AjjlZSQKI6M8Og")

    product_name = input("Enter product name: ").strip()
    audience = input("Enter target audience: ").strip()

    if not product_name or not audience:
        raise ValueError("Product name and audience cannot be empty.")

    prompt = build_prompt(product_name, audience)

    try:
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.8,  # a bit creative
                max_output_tokens=300
            )
        )
        print("\n===== Gemini Output =====\n")
        print((response.text or "").strip())

    except Exception as e:
        print("Error calling Gemini:", e)

if __name__ == "__main__":
    main()
