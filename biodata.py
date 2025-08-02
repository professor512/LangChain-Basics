from google import genai
from getpass import getpass


gemini_key = getpass("Enter your key: ")
client = genai.Client(api_key=gemini_key)

chat_history = []
biodata = """Name: Aanya Verma  
Age: 27  
City: Bangalore  
Profession: Software Engineer  
Hobbies: Painting, Trekking, and Cooking  
Relationship Status: Single  
Favorite Language: Python"""
chat_history.append(biodata +"\n")
while True:
    user_input = input(f"You: ")
    chat_history.append(f"You: {user_input}")

    prompt = "\n".join(chat_history) + f"Gemini: "

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    reply = f"Gemini:  {response.text}\n"    
    chat_history.append(reply)
    print(reply)
