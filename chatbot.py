from fuzzywuzzy import fuzz

def chatbot_response(user_input):
    user_input = user_input.lower()

    responses = {
        "hello": "Hi there! How can I help you?",
        "how are you": "I'm just a bunch of code, but I'm good! 😊",
        "your name": "I'm a free Python chatbot 🤖",
        "bye": "Goodbye! See you soon!",
        "help": "You can say hello, ask my name, or say bye.",
        "hi": "You can say hello, ask my name, or say bye."
    }

    for key in responses:
        if fuzz.partial_ratio(user_input, key) > 80:
            return responses[key]

    return "Hmm... mujhe samajh nahi aaya. Kuch aur pucho 🙂"

print("🤖 Chatbot is active! Type 'bye' to exit.")

while True:
    user_input = input("You: ")
    if user_input.lower() == "bye":
        print("Bot: Goodbye!")
        break
    response = chatbot_response(user_input)
    print("Bot:", response)
