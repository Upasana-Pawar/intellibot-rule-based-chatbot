from datetime import datetime

POSITIVE_WORDS = [
    "happy",
    "awesome",
    "great",
    "good",
    "excellent",
    "fantastic",
    "wonderful"
]

NEGATIVE_WORDS = [
    "sad",
    "angry",
    "bad",
    "upset",
    "depressed",
    "terrible",
    "awful"
]


def get_current_time():
    return datetime.now().strftime("%H:%M:%S")


def get_current_date():
    return datetime.now().strftime("%d-%m-%Y")


def analyze_sentiment(text):
    text = text.lower()

    if any(word in text for word in POSITIVE_WORDS):
        return "positive"

    if any(word in text for word in NEGATIVE_WORDS):
        return "negative"

    return "neutral"


def perform_calculation(expression):
    try:
        return eval(expression)
    except:
        return None