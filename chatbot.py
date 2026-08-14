import re
from knowledge_base import FAQS
from responses import get_random_response
from utils import (
    get_current_time,
    get_current_date,
    analyze_sentiment,
    perform_calculation
)

BOT_NAME = "IntelliBot"

user_name = ""
conversation_count = 0

print("=" * 60)
print("                    INTELLIBOT")
print("          Advanced Rule-Based Assistant")
print("=" * 60)
print("Type 'help' to see available commands.")
print("Type 'bye' to exit.\n")

history_file = open("chat_history.txt", "a", encoding="utf-8")

while True:

    user_input = input("You: ").strip()

    if not user_input:
        print(f"\n{BOT_NAME}: Please enter a message.\n")
        continue

    history_file.write(f"User: {user_input}\n")

    conversation_count += 1

    lower_input = user_input.lower()

    # -------------------------
    # Greetings
    # -------------------------
    if any(word in lower_input for word in ["hello", "hi", "hey"]):

        response = get_random_response("greetings")

    # -------------------------
    # Name Recognition (Regex)
    # -------------------------
    elif re.search(r"(my name is|i am|i'm)\s+([a-zA-Z]+)", lower_input):

        match = re.search(
            r"(my name is|i am|i'm)\s+([a-zA-Z]+)",
            lower_input
        )

        user_name = match.group(2)

        response = (
            f"Nice to meet you, "
            f"{user_name.title()}!"
        )

    # -------------------------
    # Recall Name
    # -------------------------
    elif "what is my name" in lower_input:

        if user_name:
            response = (
                f"Your name is "
                f"{user_name.title()}."
            )
        else:
            response = (
                "I don't know your name yet. "
                "Try saying 'My name is John'."
            )

    # -------------------------
    # Time
    # -------------------------
    elif "time" in lower_input:

        response = (
            f"Current Time: "
            f"{get_current_time()}"
        )

    # -------------------------
    # Date
    # -------------------------
    elif "date" in lower_input:

        response = (
            f"Today's Date: "
            f"{get_current_date()}"
        )

    # -------------------------
    # Joke
    # -------------------------
    elif "joke" in lower_input:

        response = get_random_response("jokes")

    # -------------------------
    # Quote
    # -------------------------
    elif "quote" in lower_input:

        response = get_random_response("quotes")

    # -------------------------
    # Calculator
    # -------------------------
    elif lower_input.startswith("calculate"):

        expression = (
            lower_input
            .replace("calculate", "")
            .strip()
        )

        result = perform_calculation(expression)

        if result is not None:
            response = f"Result: {result}"
        else:
            response = (
                "Invalid mathematical "
                "expression."
            )

    # -------------------------
    # Sentiment Analysis
    # -------------------------
    elif analyze_sentiment(lower_input) == "positive":

        response = (
            "That's wonderful to hear!"
        )

    elif analyze_sentiment(lower_input) == "negative":

        response = (
            "I'm sorry you're feeling "
            "that way. I hope things "
            "improve soon."
        )

    # -------------------------
    # Statistics
    # -------------------------
    elif lower_input == "stats":

        response = (
            f"Session Statistics\n"
            f"------------------\n"
            f"Messages exchanged: "
            f"{conversation_count}"
        )

    # -------------------------

    # -------------------------
    # FAQ Knowledge Base
    # -------------------------

    elif lower_input in FAQS:

        response = FAQS[lower_input]
    # -------------------------
    
    
    # Help Menu
    # -------------------------
    elif lower_input == "help":

        response = """
AVAILABLE COMMANDS
------------------

Greetings:
  hello
  hi
  hey

Personalization:
  my name is <your name>
  i am <your name>
  i'm <your name>
  what is my name

Utilities:
  time
  date
  calculate 25+5

Fun:
  joke
  quote

Statistics:
  stats

Exit:
  bye
"""

    # -------------------------
    # Goodbye
    # -------------------------
    elif lower_input == "bye":

        response = get_random_response(
            "goodbye"
        )

        print(
            f"\n{BOT_NAME}: "
            f"{response}"
        )

        history_file.write(
            f"{BOT_NAME}: "
            f"{response}\n"
        )

        break

    # -------------------------
    # Unknown Input
    # -------------------------
    else:

        response = (
            "Sorry, I didn't "
            "understand that.\n"
            "Type 'help' to view "
            "available commands."
        )

    print(
        f"\n{BOT_NAME}: "
        f"{response}\n"
    )

    history_file.write(
        f"{BOT_NAME}: "
        f"{response}\n"
    )

history_file.close()

print("\nChat history saved to chat_history.txt")
print("Thank you for using IntelliBot!")