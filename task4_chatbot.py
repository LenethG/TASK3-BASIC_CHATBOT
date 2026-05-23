def chatbot(user_input):
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "I don't understand that."

print("Chatbot is running! Type 'bye' to stop.")

while True:
    user_input = input("You: ")
    response = chatbot(user_input)
    print("Bot:", response)
    if user_input == "bye":
        break