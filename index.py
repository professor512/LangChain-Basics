import streamlit as st
from google import genai

# Input API key securely
client = None
client = genai.Client(api_key="AIzaSyBcyvuWFUOTCL43XXGhow99AABrhtWe9X4")

# Initialize chat history in session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Chat input box
user_input = st.text_input("You:", key="user_input")

if user_input:
    st.session_state.chat_history.append(f"You: {user_input}")

    # Create prompt using history
    prompt = "\n".join(st.session_state.chat_history) + "Gemini: "

    if user_input.lower() == "exit":
        st.write("Goodbye!")
    else:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
        )
        reply = f"Gemini: {response.text}"
        st.session_state.chat_history.append(reply)

# Display the chat history
for line in st.session_state.chat_history:
    st.markdown(line)
