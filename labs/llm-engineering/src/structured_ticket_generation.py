
import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types
from pydantic import ValidationError

from ticket_schema import GeminiSupportTicket, SupportTicket


load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing.")

client = genai.Client(api_key=api_key)

support_message = """
Hi, my name is John. I was charged twice for my monthly subscription.
I have already contacted support once, but the issue is unresolved.
Please investigate this urgently.
"""

prompt = f"""
Analyze the following customer support message.

Classify the ticket using the information provided.
Do not invent customer information or events.

Customer message:
{support_message}
"""


# STEP 1: Call the Gemini API

try:
    response = client.models.generate_content(
        #model="gemini-3.5-flash-lite",
        model="invalid-model-for-testing",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=GeminiSupportTicket,
            temperature=0.2,
        ),
    )

except errors.APIError as error:
    print("Gemini API request failed.")
    print(error)
    raise SystemExit(1)


# STEP 2: Check whether a usable response exists

if not response.text or not response.text.strip():
    print("Gemini returned an empty response.")
    raise SystemExit(1)


print("\n--- RAW GEMINI RESPONSE ---\n")
print(response.text)


# STEP 3: Validate the response using Pydantic

try:
    ticket = SupportTicket.model_validate_json(response.text)

    print("\n--- PYDANTIC VALIDATION ---\n")
    print("Validation successful")
    print(ticket.model_dump(mode="json"))

except ValidationError as error:
    print("\nApplication validation failed.")
    print(error)
    raise SystemExit(1)
