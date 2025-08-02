from google import genai
from getpass import getpass

gemini_key =    getpass("Enter your key: ")
client = genai.Client(api_key = gemini_key)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Tell me about shivaji maharaj in one short paragraph",
)

print(response.text)