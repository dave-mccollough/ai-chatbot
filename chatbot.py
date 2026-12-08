from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

#Create a client that communicates with Ollama
client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")    
)


def chat():
    print("Welcome to the AI Chatbot! Type 'exit' to quit.")
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == 'exit':
            print("Exiting the chatbot. Goodbye!")
            break
        
        # Send the user input to the model and get a response
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=[{"role": "user", "content": user_input}]
        )
        
        # Print the model's response
        print(f"\nAI: ", response.choices[0].message.content.strip())


chat()