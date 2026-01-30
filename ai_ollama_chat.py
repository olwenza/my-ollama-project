# File: ai_ollama_chat.py
# Purpose: Main application file to interact with Ollama model
# using Python.   
# Run this file after setting up the environment as per Readme.md instructions.
from ollama import chat, ChatResponse
import utils.MiscUtil as MiscUtil

def run():
    print("Starting the AI chat application.")
     
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting the chat. Goodbye!")
            break

        ai_response = MiscUtil.ia_request(user_input, "Answer in less than 20 words.")
        print("AI:", ai_response.message.content)
    
if __name__ == "__main__":
    run()