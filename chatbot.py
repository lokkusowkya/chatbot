import random
from datetime import datetime
from intents import chatbot_data


def normalize(text):
    return text.lower().strip()


def get_response(user_input):

    user_input = normalize(user_input)

    # Date
    if user_input == "date":
        return datetime.now().strftime("Today's Date : %d-%m-%Y")

    # Time
    if user_input == "time":
        return datetime.now().strftime("Current Time : %I:%M %p")

    # Search predefined intents
    for intent in chatbot_data:

        for pattern in intent["patterns"]:

            if pattern in user_input:
                return random.choice(intent["responses"])

    return (
        "😔 Sorry!\n\n"
        "I don't know the answer.\n\n"
        "Try asking about:\n"
        "• Python\n"
        "• Java\n"
        "• SQL\n"
        "• HTML\n"
        "• CSS\n"
        "• AI\n"
        "• OOP\n"
        "• Placement\n"
        "• Date\n"
        "• Time"
    )