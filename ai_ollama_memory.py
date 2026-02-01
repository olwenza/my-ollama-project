# File:  ai_ollama_memory.py
# Purpose: ai chat application that takes user input, location data, and conversation memory to provide contextual responses
# using Python.   
# Run this file after setting up the environment as per Readme.md instructions.
import os 
from utils.logger import logger
import utils.MiscUtil as MiscUtil

MEMORY_FILE = os.environ.get("MEMORY_FILE")
MAX_MEMORY_LINES = int(os.environ.get("MEMORY_FILE_LINES", "1000"))
RULES_FILE = os.environ.get("RULES_FILE")
    
def run():
    logger.info("Starting the AI chat application.")
    location = MiscUtil.geo() 
    MiscUtil.add_to_memory_file(True, MEMORY_FILE, "This is the conversation we have had:\n", MAX_MEMORY_LINES)

    while True:
        # Get user input
        user_input = input("You: ")
        if user_input.lower() in ['exit', 'quit']:
            print("Exiting the chat. Goodbye!")
            break
        
        # Get memory content
        memory = MiscUtil.get_memory_file_content(MEMORY_FILE, MAX_MEMORY_LINES)
        
        # Get rules content
        rules = MiscUtil.get_rules(RULES_FILE)
         
        # Get AI response
        ai_response = MiscUtil.ia_location_memory(user_input, location, memory, rules)
        
        # Clear console
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # Print conversation
        print("You:", user_input)
        print("AI:", ai_response.message.content)
        
        # Update memory file
        up_to_dated_conversation = f"\nUser: {user_input}\nAI: {ai_response.message.content}"
        MiscUtil.add_to_memory_file(False, MEMORY_FILE, up_to_dated_conversation, MAX_MEMORY_LINES)

if __name__ == "__main__":
    run()