
from google import genai

def main():


    client = genai.Client(api_key="AIzaSyBOvxQjkwgIDaFcVPhs9AjjlZSQKI6M8Og")
    model_name = "models/gemini-2.5-flash"

    # Conversation history as a list of turns
    # We'll store simple text lines with role labels.
    history = [
        "System: You are a helpful assistant."
    ]

    print("Gemini chat started. Type 'exit' to quit.\n")

    while True:
        user_msg = input("You: ").strip()
        if user_msg.lower() in ("exit", "quit"):
            break
        if not user_msg:
            continue

        # Add the user's message to history
        history.append(f"User: {user_msg}")

        # Build context prompt from the full history
        context_prompt = "\n".join(history) + "\nAssistant:"

        # Call Gemini
        resp = client.models.generate_content(
            model=model_name,
            contents=context_prompt,
        )

        assistant_msg = (resp.text or "").strip()
        print(f"Assistant: {assistant_msg}\n")

        # Add assistant response to history
        history.append(f"Assistant: {assistant_msg}")

        print("\n===== FULL CHAT HISTORY =====\n")
        for turn in history:
            print(turn)


if __name__ == "__main__":
    main()
