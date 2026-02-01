from dotenv import load_dotenv
from ollama import chat, ChatResponse
import os
import requests
from utils.logger import logger 
from bs4 import BeautifulSoup
from typing import Optional, Dict, Any

load_dotenv()  # loads .env into environment    
AI_MODEL = os.environ.get("AI_MODEL") or "granite4:1b"

def geo():
    url = "http://ip-api.com/json/"
    response = requests.get(url).json()
    return response 

def add_to_memory_file(is_new_convo, file_name, input_content, max_lines): 
    if is_new_convo: 
        with open(file_name, 'w') as f:
            f.write(input_content)
    else:
        with open(file_name, 'a') as f:
            f.write(input_content) 
  
    with open(file_name, 'r') as f:
        lines = f.readlines()
    
    # Keep only the last max_lines lines
    memory_lines = lines[-max_lines:]
    return ''.join(memory_lines)

def get_memory_file_content(file_name, max_lines):
    if not os.path.exists(file_name):
        return ""
    
    with open(file_name, 'r') as f:
        lines = f.readlines()
    
    # Keep only the last max_lines lines
    memory_lines = lines[-max_lines:]
    return ''.join(memory_lines)

def ia_request(query, injection):
    prompt = f"""
    You are an AI assistant.
    User query: {query} {injection}             
    """
    
    response:ChatResponse = chat(
            model=AI_MODEL,
            messages=[
                {
                    "role": "user", 
                    "content": prompt
                }
            ]
    )   
    
    return response 

def ia_location_memory(query, location, memory, rules):
    injection = "Answer in less than 20 words."
    prompt = f"""
    You are an AI assistant.
    Follow these rules: {rules}
    This is our conversation up until now: {memory}
    Location: {location['city']}, {location['country']} 
    User query: {query} {injection}             
    """
    
    response: ChatResponse = chat(
            model=AI_MODEL,
            messages=[
                {
                    "role": "user", 
                    "content": prompt
                }
            ]
    )   
    return response 

def ia(query, injection, location):
    prompt = f"""
    You are an AI assistant.
    Location: {location['city']}, {location['country']} 
    User query: {query} {injection}             
    """
    
    response: ChatResponse = chat(
            model=AI_MODEL,
            messages=[
                {
                    "role": "user", 
                    "content": prompt
                }
            ]
    )   
    return response 
def scrape_webpage(url: str) -> Optional[Dict[str, Any]]:
    try:
        logger.info("Fetching URL: %s", url)

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0 (compatible; IA-Scraper/1.0)"
            },
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        title = soup.find("h1")
        paragraphs = soup.find_all("p")
        logger.info("Found %d <p> tags", len(paragraphs))

        content = "\n".join(
            p.get_text(strip=True)
            for p in paragraphs
            if p.get_text(strip=True)
        )

        return {"title": title, "content": content}

    except requests.RequestException:
        logger.exception("Error fetching the webpage")
        return None            

def create_html_file(file_name: str, page_text) -> None:
    try:
        with open(file_name, 'w', encoding='utf-8') as f:
            f.write("<h1>" + str(page_text["title"] )+ "</h1>\n\n")
            f.write(page_text["content"])
        logger.info("HTML file '%s' created successfully.", file_name)
    except IOError:
        logger.exception("Error creating HTML file '%s'.", file_name)
        
def get_rules(rules_file):
    if not rules_file or not os.path.exists(rules_file):
        logger.warning("Rules file not found: %s", rules_file)
        return ""
    
    with open(rules_file, 'r') as f:
        rules = f.read()
    
    return rules