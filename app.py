from flask import Flask, render_template, request, jsonify
from ai_chat import ask_ai
from datetime import datetime
import re
from weather import get_weather
from news import get_news
from memory import remember, recall, forget_last, clear_memory
from reminder import start_reminder, get_reminders
import threading
import time
import uuid
from email_sender import send_email, send_email_to_contact
import os
from werkzeug.utils import secure_filename


app = Flask(__name__)
pending_reminders = {}

# ----------------------------
# Home Page
# ----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# ----------------------------
# AI Chat
# ----------------------------


def reminder_worker(reminder_id, seconds, message):
    time.sleep(seconds)

    pending_reminders[reminder_id] = {
        "message": f"⏰ Reminder!\n\n{message}"
    }

@app.route("/reminders")
def reminders():

    return jsonify({
        "reminders": get_reminders()
    })

@app.route("/check_reminder/<reminder_id>")
def check_reminder(reminder_id):

    if reminder_id in pending_reminders:

        reminder = pending_reminders.pop(reminder_id)

        return jsonify({
            "done": True,
            "reply": reminder["message"]
        })


    return jsonify({
        "done": False
    })

@app.route("/ask", methods=["POST"])
def ask():

    data = request.get_json()

    message = data.get("message", "").strip()

    if not message:
        return jsonify({"reply": "Please enter a message."})

    user_message = message.lower()


    # ----------------------------
    # Built-in Commands
    # ----------------------------

    # Current Time
    if "time" in user_message:
        current_time = datetime.now().strftime("%I:%M %p")
        return jsonify({
            "reply": f"The current time is {current_time}."
        })

    # Current Date
    if "date" in user_message:
        current_date = datetime.now().strftime("%d %B %Y")
        return jsonify({
            "reply": f"Today's date is {current_date}."
        })

    # Current Day
    if "day" in user_message:
        current_day = datetime.now().strftime("%A")
        return jsonify({
            "reply": f"Today is {current_day}."
        })

    # ----------------------------
    # Calculator
    # ----------------------------

    match = re.search(r"(\d+)\s*([\+\-\*/])\s*(\d+)", user_message)

    if match:

        num1 = float(match.group(1))
        operator = match.group(2)
        num2 = float(match.group(3))

        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                return jsonify({"reply": "You cannot divide by zero."})
            result = num1 / num2

        if result == int(result):
            result = int(result)

        return jsonify({"reply": f"The answer is {result}."})


    # ----------------------------
    # Open Websites
    # ----------------------------

    if "open google" in user_message:
        return jsonify({
            "reply": "OPEN_URL:https://www.google.com"
        })

    if "open youtube" in user_message:
        return jsonify({
            "reply": "OPEN_URL:https://www.youtube.com"
        })

    if "open github" in user_message:
        return jsonify({
            "reply": "OPEN_URL:https://github.com"
        })

    if "open linkedin" in user_message:
        return jsonify({
            "reply": "OPEN_URL:https://www.linkedin.com"
        })

    # ----------------------------
    # Help Command
    # ----------------------------

    if user_message == "help" or "what can you do" in user_message:

        help_text = (
            "🤖 AI Voice Assistant Features\n\n"

            "1. 💬 AI Chat\n"
            "   • Answer general questions using Google Gemini AI.\n\n"

            "2. 🎤 Voice Interaction\n"
            "   • Understand voice commands.\n"
            "   • Respond using text-to-speech.\n\n"

            "3. 📅 Date & Time\n"
            "   • Tell the current time.\n"
            "   • Tell today's date.\n"
            "   • Tell the current day.\n\n"

            "4. 🧮 Calculator\n"
            "   • Solve basic arithmetic calculations.\n\n"

            "5. 🌐 Quick Website Access\n"
            "   • Open Google.\n"
            "   • Open YouTube.\n"
            "   • Open GitHub.\n"
            "   • Open LinkedIn.\n\n"

            "6. 💻 Smart Chat Interface\n"
            "   • Typing animation.\n"
            "   • Voice input.\n"
            "   • Voice responses.\n"
            "   • Start a new conversation.\n\n"

            "Type or speak your command to get started!"
        )

        return jsonify({"reply": help_text})


    # ----------------------------
    # Weather
    # ----------------------------

    if "weather" in user_message:

        city = user_message

        city = city.replace("what's the weather in", "")
        city = city.replace("what is the weather in", "")
        city = city.replace("tell me the weather in", "")
        city = city.replace("weather in", "")
        city = city.replace("weather", "")
        city = city.replace("?", "")
        city = city.strip()

        return jsonify({
            "reply": get_weather(city.title())
        })
    
    # ----------------------------
    # News
    # ----------------------------

    news_keywords = [
        "news",
        "headlines",
        "latest news",
        "today's news",
        "current news"
    ]

    if any(keyword in user_message for keyword in news_keywords):

        headlines = get_news()

        reply = "📰 Today's Top Headlines:\n\n"

        for i, headline in enumerate(headlines, start=1):
            reply += f"{i}. {headline}\n\n"

        return jsonify({
            "reply": reply
        })


    # ----------------------------
    # Memory
    # ----------------------------

    if user_message.startswith("remember"):

        text = message[len("remember"):].strip()

        if text == "":
            return jsonify({"reply": "Please tell me what you want me to remember."})

        return jsonify({"reply": remember(text)})


    if "what do you remember" in user_message or "show memory" in user_message:

        memories = recall()

        if isinstance(memories, list):

            reply = "🧠 Here's what I remember:\n\n"

            for i, item in enumerate(memories, start=1):
                reply += f"{i}. {item}\n\n"

            return jsonify({"reply": reply})

        return jsonify({"reply": memories})


    if "forget last" in user_message:

        return jsonify({"reply": forget_last()})


    if "clear memory" in user_message:

        return jsonify({"reply": clear_memory()})

    # ----------------------------
    # Reminder
    # ----------------------------

    if "remind me in" in user_message:

        try:

            match = re.search(
                r"remind me in (\d+) (second|seconds|minute|minutes) to (.+)",
                user_message
            )

            if match:

                amount = int(match.group(1))
                unit = match.group(2)
                reminder_text = match.group(3)

                seconds = amount

                if "minute" in unit:
                    seconds *= 60


                reminder_id = str(uuid.uuid4())


                thread = threading.Thread(
                    target=reminder_worker,
                    args=(reminder_id, seconds, reminder_text)
                )

                thread.daemon = True
                thread.start()


                return jsonify({
                    "reply": f"Okay! I'll remind you in {amount} {unit} to {reminder_text}.",
                    "reminder_id": reminder_id
                })


        except Exception as e:
            print("Reminder Error:", e)


        return jsonify({
            "reply": "I couldn't understand the reminder."
        })

    # ----------------------------
    # Email
    # ----------------------------

    if "send" in user_message and "email" in user_message:

        try:

            match = re.search(
                r"send (?:an )?email to (.+?) saying (.+)",
                user_message
            )

            print("EMAIL MATCH:", match)

            if match:

                contact_name = match.group(1).strip()
                email_message = match.group(2).strip()

                print("CONTACT:", contact_name)
                print("MESSAGE:", email_message)


                success = send_email_to_contact(
                    contact_name,
                    "Message from AI Voice Assistant",
                    email_message
                )


                if success:

                    return jsonify({
                        "reply": f"📧 Email sent successfully to {contact_name}."
                    })

                else:

                    return jsonify({
                        "reply": f"❌ I couldn't send email to {contact_name}. Check contact details."
                    })


        except Exception as e:

            print("EMAIL ERROR:", e)


        return jsonify({
            "reply": "Try: Send an email to me saying hello"
        })


    # ----------------------------
    # Gemini AI
    # ----------------------------
    try:

        reply = ask_ai(message)

        return jsonify({
            "reply": reply
        })

    except Exception as e:

        print("Error:", e)

        return jsonify({
            "reply": "Sorry, I couldn't connect to Gemini AI."
        })


# ----------------------------
# Run App
# ----------------------------
if __name__ == "__main__":
    app.run(debug=True)