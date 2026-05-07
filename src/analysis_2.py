import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

conn = sqlite3.connect("D:\Project\weather-pipeline\database\weather.db")

query = """
SELECT city, temperature, timestamp
FROM weather
WHERE timestamp >= datetime('now', '-30 days')
"""

df = pd.read_sql(query, conn)

for city in df['city'].unique():

    city_data = df[df['city'] == city]

    plt.plot(
        city_data['timestamp'],
        city_data['temperature'],
        label=city
    )

plt.legend()
plt.xticks(rotation=45)
plt.title("30-Day Temperature Trends")
plt.xlabel("Date")
plt.ylabel("Temperature (°C)")
plt.show()