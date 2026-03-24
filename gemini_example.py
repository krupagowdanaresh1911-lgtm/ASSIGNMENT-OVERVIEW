import google.generativeai as genai
import os

api_key = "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"
genai.configure(api_key=api_key)

def main():
    try:
        model = genai.GenerativeModel(model_name="gemini-2.5-flash")


        user_input = input("Enter your prompt: ")

        response = model.generate_content(user_input)


        print(response.text)


    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()