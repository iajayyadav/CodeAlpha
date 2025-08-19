print("👋 Hi! I'm your chatbot.")

while True:
    s = input("You: ").strip().lower()

    if s in ['hi', 'hello', 'hey']:
        print("Bot: Hello! 😊 How are you?")
    elif s in ['fine', 'i am fine', "i'm fine", "doing well"]:
        print("Bot: That’s great to hear! 😄")
    elif s in ['not good', 'sad', 'bad', "i'm sad"]:
        print("Bot: Oh no 😢. I'm here if you want to talk.")
    elif s in ['who are you']:
        print("Bot: I'm a simple Python chatbot created to talk with you!")
    elif s in ['what can you do', 'help']:
        print("Bot: I can chat with you, respond to basic messages, and cheer you up! 🌈")
    elif s in ['thank you', 'thanks']:
        print("Bot: You’re welcome! 🙏")
    elif s in ['bye', 'goodbye', 'see you']:
        print("Bot: Nice talking to you. See you later! 👋")
        break
    elif s in ['what is your name']:
        print("Bot: You can call me ChatBuddy 🤖")
    elif s in ['how old are you']:
        print("Bot: I was born when this code started running! 😄")
    elif s in ['do you like me', 'you like me']:
        print("Bot: Of course I do! You're awesome! 🥳")
    else:
        print("Bot: Sorry, I didn’t understand that. 🤔 Try saying 'help' to see what I can do.")
