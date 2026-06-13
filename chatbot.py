
def chatbot():
    print("=" * 50)
    print("        CODEALPHA CHATBOT")
    print("=" * 50)
    print("Type 'bye' to exit.\n")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi! Nice to meet you.")

        elif user == "hi":
            print("Bot: Hello!")

        elif user == "how are you":
            print("Bot: I'm fine, thanks for asking!")

        elif user == "your name":
            print("Bot: My name is CodeAlpha Bot.")

        elif user == "who created you":
            print("Bot: I was created using Python.")

        elif user == "help":
            print("Bot: Try saying hello, how are you, or bye.")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()