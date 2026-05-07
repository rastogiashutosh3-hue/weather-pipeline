import os
from dotenv import load_dotenv

from weather_service import WeatherPipeline
from reporter import WeatherReporter
from monitor import Monitor

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")

DB_NAME = r"D:\Project\weather-pipeline\database\weather.db"

CITIES = ["Delhi", "Mumbai", "London"]

pipeline = WeatherPipeline(API_KEY, DB_NAME)

pipeline.run_pipeline(CITIES)

reporter = WeatherReporter(DB_NAME)

reporter.generate_temperature_report()

reporter.close()

monitor = Monitor("logs/pipeline.log")

monitor.check_logs()