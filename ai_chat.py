import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)



def ask_ai(prompt):
    try:
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=f"""
You are a voice assistant.
Answer in 2-3 short sentences.
Keep answers under 60 words unless the user specifically asks for a detailed explanation.

User: {prompt}
"""
        )

        return response.text

    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I couldn't connect to Gemini AI."