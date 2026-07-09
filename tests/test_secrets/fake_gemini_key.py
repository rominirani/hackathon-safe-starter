# This file contains a fake Gemini/Google API key for testing gitleaks detection.
# Pattern: AIzaSy followed by 33 alphanumeric characters

from google import genai

# ❌ VULNERABLE: Hardcoded API key!
client = genai.Client(api_key="AIzaSyDaGmWKa4JsXZ7RnFNOPQRSTUVWXYZ01234")
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="This key will be caught by gitleaks!"
)
