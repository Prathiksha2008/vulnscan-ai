from dotenv import load_dotenv
import os
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options={"timeout": 60000}
)

print("Testing Gemini...")

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain HTTPS in two simple sentences."
)

print(response.text)