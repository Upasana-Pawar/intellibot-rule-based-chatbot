import random

RESPONSES = {
    "greetings": [
        "Hello there!",
        "Hi! Nice to see you.",
        "Greetings!",
        "Hey! How can I help?"
    ],

    "goodbye": [
        "Goodbye!",
        "See you later!",
        "Have an amazing day!",
        "Take care!"
    ],

    "jokes": [
        "Why do programmers prefer dark mode? Because light attracts bugs.",
        "Debugging is like being the detective in a crime movie where you are also the murderer.",
        "Why did Python go to therapy? Too many exceptions.",
        "Programmers don't like nature. It has too many bugs."
    ],

    "quotes": [
        "Success is the sum of small efforts repeated every day.",
        "Believe you can and you're halfway there.",
        "Discipline beats motivation.",
        "Small progress is still progress."
    ]
}


def get_random_response(category):
    return random.choice(RESPONSES[category])