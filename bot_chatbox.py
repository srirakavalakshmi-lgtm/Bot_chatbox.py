def get_reply(user_message):
    msg = user_message.strip().lower()

    if not msg:
        return "Please type a message."
    if msg in ("hello", "hi", "hey"):
        return "Hi!"
    if msg in ("how are you", "how are you?"):
        return "I'm fine, thanks!"
    if msg in ("bye", "exit", "quit"):
        return "Goodbye!"
    return "I didn't understand that. Try 'hello', 'how are you', or 'bye'."


def main():
    print("=== Basic Chatbot ===")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        reply = get_reply(user_input)
        print(f"\nBot: {reply}\n")

        if user_input.strip().lower() in ("bye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()
