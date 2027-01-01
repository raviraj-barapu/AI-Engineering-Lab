import os

#import function to load values from .env file 
from dotenv import load_dotenv
#import Google's GenAI SDK interface. 
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing.")

client = genai.Client(api_key=api_key)

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain what a Large Language Model is. Give three practical enterprise use cases.",
)

print("\n--- MODEL RESPONSE ---\n")
print(response.text)

print("\n--- RESPONSE OBJECT ---")
print(type(response))

print("\n--- USAGE METADATA ---")
print(response.usage_metadata)

print("\n--- MODEL VERSION ---")
print(response.model_version)