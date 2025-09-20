# Simple Chatbot
def chatbot_reply(user_input):
    # make everything lowercase so matching is easy
    text = user_input.lower()

    # checking conditions
    if text in ["hello", "hi", "hey"]:
        return "Hi there! 👋 Nice to see you."
    elif text in ["how are you", "hru", "how r u"]:
        return "I'm doing great 😃 Thanks for asking!"
    elif text in ["bye", "goodbye", "see you"]:
        return "Goodbye! Take care! 👋"
    else:
        return "Hmm... I don't know how to reply to that 😅"

# main loop
print("=== Welcome to my simple Chatbot 🤖 ===")
print("Type 'bye' anytime to exit.\n")

while True:
    user_text = input("You: ")   # user types something
    
    # exit condition
    if user_text.lower() in ["bye", "goodbye", "see you"]:
        print("Bot: Goodbye! 👋")
        break
    
    # get reply from function
    reply = chatbot_reply(user_text)
    print("Bot:", reply)
