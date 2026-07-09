"""
Secure Gemini API Usage — Hackathon Starter
============================================
This example demonstrates the CORRECT way to use the Gemini API
without hardcoding your API key.

Setup:
  1. Copy .env.example to .env
  2. Add your Gemini API key to .env:  GEMINI_API_KEY=your_key_here
  3. pip install google-genai python-dotenv
  4. python samples/secure_gemini.py
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from google import genai

# ✅ SECURE: API key loaded from environment variable
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))


def generate_response(prompt: str) -> str:
    """Generate a response using Gemini."""
    if not os.environ.get("GEMINI_API_KEY"):
        raise ValueError(
            "GEMINI_API_KEY not set! Copy .env.example to .env and add your key."
        )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text


if __name__ == "__main__":
    try:
        result = generate_response("What is the capital of France?")
        print(f"Gemini says: {result}")
    except ValueError as e:
        print(f"⚠️  {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
