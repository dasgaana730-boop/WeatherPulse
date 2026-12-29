import requests

# Mangaluru coordinates
latitude = 12.9141
longitude = 74.8560

# Open-Meteo API
url = "https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m",
    "timezone": "auto"
}

try:
    print("\n========== WEATHERPULSE ==========")
    print("Fetching weather information...")

    response = requests.get(url, params=params, timeout=15)
    response.raise_for_status()

    data = response.json()
    weather = data["current"]

    print("\n---------- WEATHER REPORT ----------")
    print("Location: Mangaluru, Karnataka")
    print("Last Weather Update:", weather["time"])
    print("Temperature:", weather["temperature_2m"], "°C")
    print("Humidity:", weather["relative_humidity_2m"], "%")
    print("Feels Like:", weather["apparent_temperature"], "°C")
    print("Wind Speed:", weather["wind_speed_10m"], "km/h")
    print("------------------------------------")
    print("Weather data fetched successfully!")

except requests.exceptions.RequestException as error:
    print("Unable to connect to the weather API.")
    print("Error:", error)

except (KeyError, ValueError) as error:
    print("Unable to process weather information.")
    print("Error:", error)