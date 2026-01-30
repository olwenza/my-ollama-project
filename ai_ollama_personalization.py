# File: ai_ollama_personalization.py
# Purpose: ai chat application that takes user input and location data to provide contextual responses
# using Python.   
# Run this file after setting up the environment as per Readme.md instructions.
from ast import main
from ollama import chat, ChatResponse
import os
import requests
import utils.MiscUtil as MiscUtil

def run():
    location = MiscUtil.geo()
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting the chat. Goodbye!")
            break

        ai_response = MiscUtil.ia(user_input, "Answer in less than 20 words.", location)
        print("AI:", ai_response.message.content)
        
if __name__ == "__main__":
    run()