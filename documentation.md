🌦️ Weather Data Pipeline System


📌 Project Overview

The Weather Data Pipeline System is a complete end-to-end data engineering project developed using Python and SQLite. The system extracts real-time weather information from the OpenWeatherMap API, processes and validates the data, stores it in a relational database, and generates analytical reports and monitoring logs.
The project demonstrates core data engineering concepts including ETL pipeline development, API integration, database management, scheduling, monitoring, data validation, and automated reporting.

🎯 Project Objectives

The main objectives of this project are:
Collect real-time weather data using APIs
Build an automated ETL pipeline
Store historical weather records in SQLite
Perform weather trend analysis
Generate reports and visualizations
Implement logging and monitoring
Demonstrate modular and scalable software architecture

🏗️ System Architecture Overview

📊 Architecture Flow

OpenWeatherMap API
        ↓
API Client Layer
        ↓
ETL Processing Layer
        ↓
Data Validation Layer
        ↓
SQLite Database
        ↓
Reporting & Analysis
        ↓
Monitoring & Logging

⚙️ Technologies Used

Technology          Purpose

Python               Core programming language
SQLite               Database storage
Pandas               Data analysis
Matplotlib           Data visualization
OpenWeatherMap API   Weather data source
Logging Module       System monitoring
Schedule Library     Task scheduling
dotenv               Environment variable management

📁 Project Structure

weather-pipeline/
│
├── src/
│   ├── api_client.py
│   ├── database.py
│   ├── weather_service.py
│   ├── reporter.py
│   ├── scheduler.py
│   ├── monitor.py
│   ├── analysis.py
│   └── main.py
│
├── database/
│   └── weather.db
│
├── logs/
│   └── pipeline.log
│
├── reports/
│
├── docs/
│   └── documentation.md
│
├── requirements.txt
└── .env

🔧 Setup and Installation Instructions

1️⃣ Clone Repository
Bash
git clone <repository-url>

2️⃣ Navigate to Project Directory
Bash
cd weather-pipeline

3️⃣ Install Dependencies
Bash
pip install -r requirements.txt

4️⃣ Create .env File
Create a .env file in the project root directory.
Environment
OPENWEATHER_API_KEY=your_api_key_here

5️⃣ Run the Application
Bash
python src/main.py

API Integration Guide

API Provider

Weather data is fetched using:
OpenWeatherMap API⁠�

Endpoint Used

http://api.openweathermap.org/data/2.5/weather

Example API Request

params = {
    "q": city,
    "appid": API_KEY,
    "units": "metric"
}

Example Response

{
  "main": {
    "temp": 34.5,
    "humidity": 72,
    "pressure": 1008
  },
  "weather": [
    {
      "description": "clear sky"
    }
  ]
}

🗄️ Database Schema

Database Name

weather.db

📊 Weather Table Schema
Column Name         Data Type      Description

id                   INTEGER       Primary Key
city                 TEXT          City name
temperature          REAL          Temperature in Celsius
humidity             INTEGER       Humidity percentage
pressure             INTEGER       Atmospheric pressure
rainfall             REAL          Rainfall in mm
weather              TEXT          Weather condition
timestamp            DATETIME      Record creation time


🧩 Database Schema Diagram

+------------------------------------------------+
|                    weather                     |
+------------------------------------------------+
| id            INTEGER PRIMARY KEY              |
| city          TEXT                             |
| temperature   REAL                             |
| humidity      INTEGER                          |
| pressure      INTEGER                          |
| rainfall      REAL                             |
| weather       TEXT                             |
| timestamp     DATETIME                         |
+------------------------------------------------+

🔄 ETL Workflow Explanation

1️⃣ Extract

The API client fetches weather data from OpenWeatherMap.
 
File:
api_client.py

2️⃣ Transform

The ETL layer:
extracts relevant fields
converts data types
handles missing rainfall values
validates incoming data

File:
weather_service.py

3️⃣ Load

Processed data is inserted into SQLite database.

File:
database.py


📈 Reporting and Analysis

The project supports multiple weather analyses including:
Highest average temperature
Temperature trends
Humidity vs rainfall correlation
Seasonal weather analysis
Peak temperature hours

Reports are generated using:
SQL queries
Pandas
Matplotlib

📊 Example Analysis Query

SELECT city,
AVG(temperature) AS avg_temp
FROM weather
GROUP BY city
ORDER BY avg_temp DESC;

📡 Monitoring and Logging

The monitoring system tracks:
successful API calls
failed API requests
database operations
pipeline execution status

Logs are stored in:
logs/pipeline.log

🧪 Data Validation
Validation checks include:
Missing API responses
Invalid humidity values
Missing rainfall values
Duplicate entries
API connection failures

🚀 Deployment Instructions

Local Deployment
Run:
python src/main.py

Scheduled Deployment
Run scheduler:
python src/scheduler.py

The pipeline will automatically collect weather data at scheduled intervals.

📸 Screenshots Section

## ETL Pipeline Output

![ETL Output](1.png)
![AVG. and Peak Temp](2.png)
![Extreme Conditions](3.png)
![Avg Temperature](Figure_1.png)
![Temperature Trends](Figure_2.png)
![Humidity vs Rainfall](Figure_3.png)

📋 How Technical Requirements Were Met

Requirement                           Implementation

SQLite database                       Implemented using sqlite3
API integration                       OpenWeatherMap API
ETL pipeline                          Modular ETL workflow
Scheduling                            Python schedule library
Validation                            Data quality checks
Reporting                             Pandas + Matplotlib
Monitoring                            Logging system
Historical analysis                   SQL + Python analysis

✅ Conclusion

The Weather Data Pipeline System successfully demonstrates the implementation of a real-world ETL workflow using Python. The project integrates API-based data extraction, automated processing, relational database storage, monitoring, reporting, and analytical visualization into a single scalable architecture.

The project highlights practical data engineering concepts including automation, modular design, data validation, monitoring, and historical data analysis.