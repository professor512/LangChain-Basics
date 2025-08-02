def chatbot():
    print("Hello! I'm ChatSim. Type 'exit' to end the chat.")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("ChatSim: Goodbye!")
            break
        else:
            print("ChatSim: I'm just a simple bot!")

chatbot()
