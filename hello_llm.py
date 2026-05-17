import anthropic

# get he env cvariable  import os
import os       
# get the env variable from dotenv import load_dotenv
#python -m pip install python-dotenv

from dotenv import load_dotenv 

load_dotenv()  # Load environment variables from .env file
    
api_key_value = os.getenv("anthopic_api_key")  # Get the API key from environment variable


ask_Claude_Client = anthropic.Anthropic(api_key=api_key_value) 

replyFromClaude = ask_Claude_Client.messages.create(model="claude-sonnet-4-6", max_tokens=100, 
                       messages=[{"role": "user", "content": "Write a haiku about the ocean."}])

print(replyFromClaude.content[0].text)







client = anthropic.Anthropic(api_key="")