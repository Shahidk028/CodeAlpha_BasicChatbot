def get_reply(msg):
    msg = msg.lower().strip()
    if msg in ("hello", "hi", "hey"):
        return "Hi!"
    elif msg in ("how are you", "kaise ho", "kaise hoo"):
        return "I'm fine, thanks!"
    elif msg == "how are you":
        return "I'm fine, thanks!"
    elif msg == "what is your name":
        return "Main ek chhota sa chatbot hu."
    elif msg == "help":
        return "Try: hello, how are you, what is your name, bye"
    elif msg in ("bye", "exit", "quit"):
        return "Goodbye!"
    else:
        return "Sorry, samajh nahi aaya."

print("Chatbot shuru! ('bye' likhke band karo)")
while True:
    user = input("You: ")
    reply = get_reply(user)
    print("Bot:", reply)
    if user.lower().strip() in ("bye", "exit", "quit"):
        break