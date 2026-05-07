from api_client import WeatherAPI
from database import DatabaseManager
import logging
import os

class WeatherPipeline:

    def __init__(self, api_key, db_name):

        self.api = WeatherAPI(api_key)
        self.db = DatabaseManager(db_name)

        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

        log_path = os.path.join(BASE_DIR, "logs", "pipeline.log")

        logging.basicConfig(
        filename="log_path",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    def process_city(self, city):

        data = self.api.fetch_weather(city)

        if not data:

             logging.error(f"Failed to fetch data for {city}")

        print(f"Failed to fetch data for {city}")
        return
    
        logging.info(f"Weather data stored for {city}")
        
        rainfall=data.get("rain",{}).get("1h",0)

        transformed = (
            city,
            data["main"]["temp"],
            data["main"]["humidity"],
            data["main"]["pressure"],
            rainfall,
            data["weather"][0]["description"]
        )

        self.db.insert_weather(transformed)

        print(f"{city} weather stored successfully")

    def run_pipeline(self, cities):

        self.db.create_tables()

        for city in cities:
            self.process_city(city)

        self.db.close()