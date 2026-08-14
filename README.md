# 🤖 IntelliBot

> **An Advanced Rule-Based Virtual Assistant Built with Python**
>
> IntelliBot is an interactive command-line chatbot that leverages rule-based Natural Language Processing (NLP), pattern matching, and a built-in knowledge base to deliver intelligent responses, answer frequently asked questions, perform calculations, analyze sentiment, and engage users through conversational interactions.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![NLP](https://img.shields.io/badge/NLP-Rule--Based-green)
![Status](https://img.shields.io/badge/Status-Completed-success)
![License](https://img.shields.io/badge/License-MIT-orange)

---

## 🌟 Project Overview

IntelliBot was developed as part of an AI Internship Program to demonstrate the fundamentals of conversational AI using a rule-based architecture.

Unlike basic chatbots that rely solely on keyword matching, IntelliBot combines:

* Pattern Matching
* Regular Expressions (Regex)
* Intent Recognition
* Sentiment Analysis
* Knowledge Base Retrieval
* Session Personalization

to create a more engaging conversational experience.

---

## 🚀 Features

### 💬 Smart Conversation Engine

* Recognizes greetings and common conversational patterns
* Handles unknown inputs gracefully
* Supports multiple ways of expressing the same intent

### 👤 User Personalization

* Stores user names during the session
* Recalls user information on request

**Example**

```text
You: I am Upasana

IntelliBot: Nice to meet you, Upasana!

You: What is my name

IntelliBot: Your name is Upasana.
```

---

### 📚 FAQ Knowledge Base

IntelliBot includes an integrated knowledge base capable of answering questions about:

* Artificial Intelligence
* Machine Learning
* Python Programming
* Natural Language Processing
* Data Science
* Deep Learning
* Generative AI
* Chatbots
* Career Guidance

**Example**

```text
You: What is AI?

IntelliBot: Artificial Intelligence (AI) is the simulation of human intelligence in machines that can learn, reason, and solve problems.
```

---

### 😊 Sentiment Analysis

Detects positive and negative sentiments in user messages and responds appropriately.

**Example**

```text
You: I am feeling great today

IntelliBot: That's wonderful to hear!
```

```text
You: I feel sad

IntelliBot: I'm sorry you're feeling that way. I hope things improve soon.
```

---

### 🧮 Built-in Calculator

Perform mathematical calculations directly through chat.

**Example**

```text
You: calculate 25 * 4

IntelliBot: Result: 100
```

---

### 🕒 Date & Time Assistant

Provides current system date and time.

**Commands**

```text
time
date
```

---

### 😂 Random Joke Generator

Returns technology and programming-themed jokes.

**Example**

```text
You: joke

IntelliBot: Why do programmers prefer dark mode? Because light attracts bugs.
```

---

### 💡 Motivational Quote Generator

Provides inspirational quotes.

**Example**

```text
You: quote

IntelliBot: Discipline beats motivation.
```

---

### 📊 Session Statistics

Tracks conversation activity during the session.

**Example**

```text
You: stats

IntelliBot:
Messages exchanged: 12
```

---

### 📝 Chat History Logging

Every conversation is automatically saved to:

```text
chat_history.txt
```

allowing future review and debugging.

---

## 🏗️ Project Structure

```text
IntelliBot/
│
├── chatbot.py
├── responses.py
├── utils.py
├── knowledge_base.py
├── chat_history.txt
├── requirements.txt
├── README.md
│
└── images/
    └── intellibot-demo.png
```

---

## 🧠 How IntelliBot Works

IntelliBot follows a Rule-Based NLP Architecture.

```text
User Input
     │
     ▼
Text Preprocessing
     │
     ▼
Intent Detection
     │
 ┌───┼─────────────┐
 │   │             │
 ▼   ▼             ▼
Regex FAQ      Sentiment
Match Match    Analysis
 │   │             │
 └───┼─────────────┘
     ▼
Response Generation
     │
     ▼
Bot Reply
```

---

## ⚙️ Technologies Used

| Technology                  | Purpose               |
| --------------------------- | --------------------- |
| Python                      | Core Development      |
| Regular Expressions (Regex) | Pattern Matching      |
| File Handling               | Chat Logging          |
| Datetime Module             | Date & Time Functions |
| Random Module               | Dynamic Responses     |
| Rule-Based NLP              | Intent Recognition    |

---

## 📸 Screenshots

### IntelliBot Running in Terminal

Add your screenshot here after uploading it to:

```text
images/intellibot-demo.png
```

```markdown
![IntelliBot Demo](images/intellibot-demo.png)
```

---

## ▶️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/intellibot-rule-based-chatbot.git
```

### Navigate to Project

```bash
cd intellibot-rule-based-chatbot
```

### Run IntelliBot

```bash
python chatbot.py
```

---

## 🎮 Available Commands

### Greetings

```text
hello
hi
hey
```

### Personalization

```text
my name is John
i am John
i'm John
what is my name
```

### Utilities

```text
time
date
calculate 10+5
```

### Fun Features

```text
joke
quote
```

### Knowledge Base

```text
what is ai
what is machine learning
what is python
what is nlp
what is data science
what is deep learning
what is generative ai
what can you do
who created you
```

### Other

```text
stats
help
bye
```

---

## 📈 Learning Outcomes

This project helped develop practical skills in:

* Python Programming
* Natural Language Processing Fundamentals
* Rule-Based AI Systems
* Pattern Matching with Regex
* Conversational Flow Design
* Intent Recognition
* Modular Software Development
* Git & GitHub Version Control

---

## 🔮 Future Enhancements

Planned improvements include:

* GUI Version using Tkinter
* Voice Assistant Integration
* Weather API Integration
* Multi-Language Support
* SQLite Database Storage
* User Authentication
* Advanced Intent Classification
* Integration with Generative AI Models
* Web-Based Chat Interface

---

## 👩‍💻 Author

### Upasana Pawar

**MSc Applied Computer Science & Artificial Intelligence**

* AI Engineer Aspirant
* Python Developer
* Generative AI Enthusiast
* Prompt Engineering Practitioner


---

## ⭐ Support

If you found this project useful or interesting, please consider giving it a **Star ⭐** on GitHub.

Your support helps improve the project and motivates future development.
