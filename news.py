import os
import requests

from dotenv import load_dotenv, find_dotenv
load_dotenv(find_dotenv())

API_KEY = os.getenv("NEWS_API_KEY")

def get_news():

    try:

        url = (
            f"https://newsapi.org/v2/everything?"
            f"q=India&sortBy=publishedAt&language=en&apiKey={API_KEY}"
        )

        response = requests.get(url)

        data = response.json()
        print(data)

        if data["status"] != "ok":
            return ["Sorry, I couldn't fetch the news."]

        articles = data["articles"]

        if not articles:
            return ["No news available."]


        headlines = []

        for article in articles[:5]:
            headlines.append(article["title"])

        return headlines

    except Exception as e:
        print("News Error:", e)
        return ["Something went wrong while fetching the news."]