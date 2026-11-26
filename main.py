def chatbot():
    print("===== WELCOME TO DEVANSH'S CHATBOT =====")
    print("Type 'bye' to exit.")

    while True:
        user = input("\nYou: ").lower().strip()

        if user == "hello" or user == "hi":
            print("Bot: Hi Devansh! How can I help you?")
        elif user == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user == "what is your name":
            print("Bot: I am Devansh's CodeAlpha Chatbot.")
        elif user == "help":
            print("Bot: You can say hello, ask how I am, or say bye.")
        elif user == "bye":
            print("Bot: Goodbye Devansh! Have a nice day!")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()
