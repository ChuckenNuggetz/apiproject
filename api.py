import requests
import json

API_KEY = "9a527da933f6e936cf37c59eb63cb805"
CITY = str(input("Which city would you like to check the weather in? "))
URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&units=imperial&appid={API_KEY}"

response = requests.get(URL)
data = response.json()

if response.status_code != 200:
    print("Invalid city name. Please check your spelling and try again.")
else:
    temperature = data['main']['temp']
    status = data['weather'][0]['description']
    print (f"The weather in {CITY} is currently {temperature}°F, with {status}.")