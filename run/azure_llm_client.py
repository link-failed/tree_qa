import os
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv("../.env")

def call_azure_llm(user_message):
    """Function to call Azure OpenAI API using the official client"""

    # Get API key from environment variable
    api_key = os.getenv('AZURE_OPENAI_API_KEY')
    if not api_key:
        raise ValueError("API key required")
    
    # Initialize Azure OpenAI client
    client = AzureOpenAI(
        api_key=api_key,
        api_version="2025-01-01-preview",
        azure_endpoint="https://dongh-mbhmswai-eastus2.cognitiveservices.azure.com"
    )
    
    # Prepare the completion parameters
    completion_params = {
        "model": "o4-mini",
        "messages": [{"role": "user", "content": user_message}]
    }
    
    # Make request using the client
    response = client.chat.completions.create(**completion_params)
    
    # Return the response content
    return response.choices[0].message.content


if __name__ == "__main__":
    result = call_azure_llm("Hello, tell me a short joke!")
    print(result)
