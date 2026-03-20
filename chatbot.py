def chatbot():
    print("🤖 Chatbot Started! Type 'exit' to stop.\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("Bot: Goodbye! 👋")
            break

        # Basic responses
        elif "hello" in user_input.lower():
            print("Bot: Hi there! 👋")

        elif "how are you" in user_input.lower():
            print("Bot: I'm just a program, but I'm doing great! 😄")

        elif "sports" in user_input.lower():
            print("Bot: I love sports! Which one do you like? ⚽🏏🏀")

        elif "name" in user_input.lower():
            print("Bot: I'm your chatbot assistant 🤖")

        else:
            print("Bot: You said ->", user_input)

# Run chatbot
chatbot()