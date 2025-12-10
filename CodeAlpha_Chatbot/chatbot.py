def chatbot():
    print("🤖 Simple Chatbot Activated! Type 'bye' to exit.")
    
    while True:
        user = input("You: ").lower()

        if user in ["hello", "hi"]:
            print("Bot: Hi! How can I help you?")
        elif user in ["how are you", "how r u"]:
            print("Bot: I'm fine, thanks! And you?")
        elif user in ["bye", "exit"]:
            print("Bot: Goodbye! 👋")
            break
        else:
            print("Bot: I don't understand, but I'm learning!")

if __name__ == "__main__":
    chatbot()
