from google import genai

def main():


    client = genai.Client(api_key="AIzaSyBOvxQjkwgIDaFcVPhs9AjjlZSQKI6M8Og")

    # 2) Prompt (example)
    prompt = "Explain black holes like I’m 10 years old."

    try:
        # 3) Send prompt to Gemini
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=prompt
        )

        # 4) Handle response
        # response.text usually contains the combined text output
        print("=== Gemini Response ===")
        print(response.text.strip() if response.text else "(No text returned)")

    except Exception as e:
        print("Error calling Gemini:", e)

if __name__ == "__main__":
    main()
