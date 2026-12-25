def chatbot():
    print("\n===== BASIC CHATBOT =====")
    print("Hello! I am a simple Python chatbot.")
    print("Type 'bye' to exit.")

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input == "hello" or user_input == "hi":
            print("Chatbot: Hello! How can I help you?")

        elif user_input == "how are you":
            print("Chatbot: I am doing great! Thank you for asking.")

        elif user_input == "what is your name":
            print("Chatbot: I am a Basic Python Chatbot.")

        elif user_input == "what can you do":
            print("Chatbot: I can respond to simple messages.")

        elif user_input == "thank you" or user_input == "thanks":
            print("Chatbot: You're welcome!")

        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a nice day!")
            break

        elif user_input == "":
            print("Chatbot: Please type something.")

        else:
            print("Chatbot: Sorry, I don't understand that message.")


def main():
    chatbot()


if __name__ == "__main__":
    main()