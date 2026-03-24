import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

def main():
    try:
        api_key = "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"

        if not api_key:
            raise ValueError("API key not found. Check .env file")

        client = OpenAI(api_key=api_key)

        user_input = input("Enter your prompt: ")

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "user", "content": user_input}
            ]
        )

        print("\nAI Response:")
        print(response.choices[0].message.content)

    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()


