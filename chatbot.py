import datetime
import random


def get_response(user_input):
  """Returns a rule-based response based on keywords in the user input."""
  text = user_input.lower().strip()

  # Greetings
  if any(word in text for word in ["hello", "hi", "hey", "greetings"]):
    return random.choice([
        "Hello! How can I help you today?",
        "Hi there! What's on your mind?",
        "Hey! Good to see you.",
    ])

  # Asking how the bot is
  elif "how are you" in text:
    return "I'm just a Python script, so I'm running smoothly! How are you?"

  # Name / Identity
  elif "your name" in text or "who are you" in text:
    return "I'm AlphaBot, a simple rule-based chatbot built for the CodeAlpha Python Internship."

  # Time & Date
  elif "time" in text:
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    return f"The current time is {current_time}."

  elif "date" in text or "day" in text:
    current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
    return f"Today is {current_date}."

  # Help / Capabilities
  elif "help" in text or "what can you do" in text:
    return (
        "I can chat with you using basic rules! Try asking me:\n"
        "- 'Hello' or 'How are you?'\n"
        "- 'What is your name?'\n"
        "- 'What time is it?' or 'What is the date?'\n"
        "- 'Tell me a joke'\n"
        "- 'Bye' to exit"
    )

  # Jokes
  elif "joke" in text:
    jokes = [
        (
            "Why do programmers prefer dark mode? Because light attracts bugs!"
        ),
        (
            "Why did the Python programmer go broke? Because he kept using"
            " 'float' instead of 'int'!"
        ),
        (
            "How many programmers does it take to change a light bulb? None,"
            " that's a hardware problem."
        ),
    ]
    return random.choice(jokes)

  # Gratitude
  elif "thank" in text:
    return "You're welcome! Let me know if you need anything else."

  # Default fallback response
  else:
    return (
        "I'm not sure how to respond to that. Type 'help' to see what I can do!"
    )


def run_chatbot():
  print("=" * 45)
  print("🤖 AlphaBot - CodeAlpha Basic Chatbot")
  print("Type 'bye', 'exit', or 'quit' to end the chat.")
  print("=" * 45)

  while True:
    user_input = input("\nYou: ")

    if not user_input.strip():
      print("AlphaBot: Please type something so we can chat.")
      continue

    # Exit condition
    if user_input.lower().strip() in ["bye", "exit", "quit", "goodbye"]:
      print("AlphaBot: Goodbye! Have a great day!")
      break

    response = get_response(user_input)
    print(f"AlphaBot: {response}")


if __name__ == "__main__":
  run_chatbot()
