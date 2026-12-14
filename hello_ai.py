from dotenv import load_dotenv
from google import genai

load_dotenv()  # reads GEMINI_API_KEY from the .env file

client = genai.Client()

print("AI chat. Type 'quit' to exit.")

while True:
    question = input("\nYou: ")
    if question.lower() == "quit":
        break

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
    )
    print("\nAI:", response.text)