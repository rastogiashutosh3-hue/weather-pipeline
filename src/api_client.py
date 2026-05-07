import requests

class WeatherAPI:

    BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

    def __init__(self, api_key):
        self.api_key = "4be9e46c2d64c6b81e6c90de913679f3"

    def fetch_weather(self, city):

        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        response = requests.get(self.BASE_URL, params=params)

        if response.status_code == 200:
            return response.json()

        return None