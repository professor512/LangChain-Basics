from tkinter import filedialog
from PIL import Image
from IPython.display import display
from google.genai import types
from google import genai

# Configure Gemini API
client = genai.Client(api_key="AIzaSyBcyvuWFUOTCL43XXGhow99AABrhtWe9X4")

# Open file picker dialog
filename = filedialog.askopenfilename(title="Select an image file")

# Load and display image
if filename:
    image = Image.open(filename)
    print(image)
    display(image)
    image.show()

    # Read image as bytes for Gemini
    with open(filename, "rb") as img_file:
        image_data = img_file.read()

    gemini_image = types.Blob(mime_type="image/png", data=image_data)

else:
    print("No file selected.")
    exit()

# Chat logic
chat_history = []

def get_responses(history):
    # Check if the user asked to use the bill image
    if "bill" in history[-1].lower():
        contents = [
            types.Content(
                parts=[
                    types.Part(text=history[-1]),
                    types.Part(inline_data=gemini_image)
                ]
            )
        ]
    else:
        contents = "\n".join(history)

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=contents,
    )
    return response.text

while True:
    question = input("You: ")
    chat_history.append(f"You: {question}")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = get_responses(chat_history)
    chat_history.append(f"Gemini: {answer}")
    print(f"Gemini: {answer}")
