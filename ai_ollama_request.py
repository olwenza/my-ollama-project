# File: ai_ollama_request.py
# Purpose: Main application file to interact with Ollama model
# using Python.   
# Run this file after setting up the environment as per Readme.md instructions.
from ollama import chat, ChatResponse
import utils.MiscUtil as MiscUtil

def run(): 
    response:ChatResponse = MiscUtil.ia_request("Tell me a grandma joke.", "Answer in less than 20 words.")
    print("AI:", response.message.content)
    
if __name__ == "__main__":
    run()
    print("Starting the AI request application.")