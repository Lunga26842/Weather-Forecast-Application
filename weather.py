import requests
from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv("API_KEY")  

print("=============================")
print("WEATHER FORECAST APP")
print("=============================")

url = "https://api.openweathermap.org/data/2.5/weather"

while True:
    
    city = input("Enter your city: ").strip().title()
    if city == "":
        print("Please enter a city")
        continue
    print("Getting weather information for ", city)

    api_key = "95212725dd6d2b9d8a0f4badf747e48d"

    url = "https://api.openweathermap.org/data/2.5/weather"

    parameters = {"q":city, 
                "appid":api_key,
                "units":"metric"
                }
    try:
        response = requests.get(url, params = parameters, timeout=10)
        
        if response.status_code == 200:
            weather_data = response.json()

            temperature = weather_data["main"]["temp"]
            if temperature > 30:
                print("It's a hot day, stay hydrated")
            elif temperature < 15:
                print("It's cold wear something warm")
            else:
                print("The weather is moderate, enoy your day")

            humidity = weather_data["main"]["humidity"]

            description = weather_data["weather"][0]["description"]

            wind_speed = weather_data["wind"]["speed"]

            feels_like = weather_data["main"]["feels_like"]

            print("Temperature: ", temperature, "°C")
            print("Humidity: ", humidity)
            print("Description: ", description)
            print("Wind Speed: ", wind_speed, "m/s")

            print("\n===WEATHER REPORT====")
            print("City: ",weather_data["name"])
            print("Temperature: ",temperature,"°C")
            print("Humidity: ",humidity,"%")
            print("Conditions: ",description)
            print("Wind Speed: ",wind_speed,"m/s")
            print("Feels like: ",feels_like, "°C")
        else:
            print("Unable to retrieve weather information.")
            print("Error: ",response.json()["message"])
    except requests.exceptions.ConnectionError:
        print("No internet connection. Please check your connection")
    except requests.exceptions.Timeout:
        print("The request took too long, please try again")

    choice = input("Would you like to search another city?(yes/no): ").lower()
    if choice == "no":
        print("Thank you for using Weather Forecast App.")
        break

