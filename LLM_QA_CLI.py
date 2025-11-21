import os
import string
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def preprocess_input(text):
    """
    Preprocesses the input text by lowercasing and removing punctuation.
    """
    if not text:
        return ""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def get_llm_response(question):
    """
    Sends the question to the Gemini API and returns the response.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Error: GEMINI_API_KEY not found in environment variables."

    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.0-flash')
        response = model.generate_content(question)
        return response.text
    except Exception as e:
        return f"Error communicating with LLM: {e}"

def main():
    print("NLP Question-and-Answering System (CLI)")
    print("Type 'exit' or 'quit' to stop.")
    print("-" * 40)

    while True:
        user_input = input("\nEnter your question: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting...")
            break

        processed_input = preprocess_input(user_input)
        print(f"Processed Question: {processed_input}")
        
        print("Thinking...")
        answer = get_llm_response(processed_input)
        print("\nAnswer:")
        print(answer)
        print("-" * 40)

if __name__ == "__main__":
    main()
