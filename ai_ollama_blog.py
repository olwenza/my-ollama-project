# File: ai_ollama_blog.py
# Purpose: ai chat application that takes user input, location data, and conversation memory to provide contextual responses
# using Python.   
# Run this file after setting up the environment as per Readme.md instructions.
import os
from utils.logger import logger
import utils.MiscUtil as MiscUtil

def run():
    # simple entry point: try to scrape a URL from the environment if provided
    url = os.environ.get("TARGET_URL")
    SCRAPED_CONTENT_FILE = str(os.environ.get("SCRAPED_CONTENT_FILE")   or "scraped_content.html")
    SCRAPED_CONTENT_FILE_2 = str(os.environ.get("SCRAPED_CONTENT_FILE_2") or "scraped_content_2.html")

    if url:
        page_text = MiscUtil.scrape_webpage(url)
        MiscUtil.create_html_file(SCRAPED_CONTENT_FILE, page_text) 
        new_page_text = generate_new_blog(page_text)
         
        MiscUtil.create_html_file(SCRAPED_CONTENT_FILE_2, new_page_text)
    else:
        logger.info("No TARGET_URL environment variable set; nothing to scrape.")        

def generate_new_blog(current_blog) -> dict:
    response_content = MiscUtil.ia_request(current_blog["content"], "Rewrite this content in between 500 and 600 words.")
    new_page_content = response_content.message.content
    response_title = MiscUtil.ia_request(current_blog["content"], "Create a 5 word title for this post.")
    new_page_title = response_title.message.content
    new_blog = {"title": new_page_title, "content": new_page_content}    

    return new_blog

if __name__ == "__main__":
    run()