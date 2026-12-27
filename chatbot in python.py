#chatbot in python

print("WELCOME TO PYTHON CHAT_BOT\n")
print("Type 'bye' to exit the chatbot.")

while True:
    user = input("\nYou: ").lower()

    if user == "hello" or user == "hi":
        print("Bot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("Bot: I am fine. Thank you!")

    elif user == "what is python":
        print("Bot: Python is a simple and powerful programming language.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence. It makes machines intelligent.")

    elif user == "do you like music":
        print("Bot: Yes! Music makes conversations more interesting.")

    elif user == "are you a robot":
        print("Bot: Yes, I am a virtual chatbot.")

    elif user == "who created you":
        print("Bot: I was created by a TIRTH GAIKWAD.")

    elif user == "tell me a joke":
        print("Bot: Why do programmers prefer dark mode?")
        print("Bot: Because light attracts bugs!")

    elif user == "what is a chatbot":
        print("Bot: A chatbot is a computer program that communicates with users.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break
    
    else:
        print("Bot: Sorry, I don't understand your question.")

