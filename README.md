# 🤖 AI Voice Assistant

An intelligent web-based AI Voice Assistant built using **Python**, **Flask**, and **Google Gemini AI**. It provides natural language conversations along with useful utilities like weather updates, latest news, reminders, memory management, email sending, voice interaction, and more through a modern chat interface.

---

## 📸 Project Preview

> *(Screenshots will be added here later.)*

---

## ✨ Features

### 🤖 AI Chat
- Powered by Google Gemini AI
- Answers general knowledge questions
- Natural conversational responses

### 🎤 Voice Interaction
- Speech-to-Text
- Text-to-Speech
- Voice commands

### 🌦 Weather
- Live weather information
- Temperature
- Weather description

### 📰 Latest News
- Fetches the latest news headlines
- Displays top current news

### 🧠 Memory
- Remember information
- Recall saved memories
- Forget last memory
- Clear all memories

### ⏰ Reminders
- Set reminders using natural language
- Reminder appears inside the chat
- Browser speaks the reminder aloud

### 📧 Email
- Send emails to saved contacts
- Gmail SMTP integration

### 🧮 Calculator
Supports basic arithmetic:
- Addition
- Subtraction
- Multiplication
- Division

### 📅 Date & Time
- Current Date
- Current Time
- Current Day

### 🌐 Quick Website Access
- Google
- YouTube
- GitHub
- LinkedIn

### 💻 Modern Web Interface
- Responsive UI
- Typing animation
- Voice responses
- Clean chat layout

---

# 🛠 Tech Stack

### Backend
- Python
- Flask

### AI
- Google Gemini AI API

### Frontend
- HTML
- CSS
- JavaScript

### APIs
- Gemini API
- OpenWeatherMap API
- NewsAPI

### Libraries
- SpeechRecognition
- pyttsx3
- requests
- python-dotenv

---

# 📁 Project Structure

```
AI-Voice-Assistant/
│
├── app.py
├── ai_chat.py
├── weather.py
├── news.py
├── memory.py
├── reminder.py
├── email_sender.py
├── contacts.py
├── system_control.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── style.css
│   └── script.js
│
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/Shraaavani/AI-Voice-Assistant.git
```

Go inside the project

```bash
cd AI-Voice-Assistant
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```
GEMINI_API_KEY=your_api_key
WEATHER_API_KEY=your_api_key
NEWS_API_KEY=your_api_key
EMAIL_ADDRESS=your_email
EMAIL_PASSWORD=your_app_password
```

---

# 📌 Future Enhancements

- File upload support
- Image upload support
- Chat history database
- User authentication
- Multiple conversations
- Dark mode
- Deployment on cloud

---

# 👩‍💻 Author

**Shravani Kamble**

- GitHub: https://github.com/Shraaavani
- LinkedIn: https://www.linkedin.com/in/shravani-kamble-9b9345346/

---

# ⭐ If you like this project

Please consider giving it a ⭐ on GitHub.
