import os
from dotenv import load_dotenv

load_dotenv("weather.env", override=True)

import requests

def get_weather(city: str) -> str:
    API_KEY = os.getenv("WEATHER_API")
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={API_KEY}"
    response = requests.get(url).json()
    if response.get("cod") != 200:
        return "City not found or API error"
    weather_desc = response["weather"][0]["description"]
    temp = response ["main"]["temp"]
    return f"{weather_desc.capitalize()}, {temp}°C"

while True:
    city = input("Enter city (or exit to quit): ").lower().strip()
    if city.lower() in ["exit", "quit"]:
        break
    print(get_weather(city))

