import sqlite3
import pandas as pd

conn = sqlite3.connect("D:\Project\weather-pipeline\database\weather.db")

# 1. Highest average temperature
query1 = """
SELECT city,
AVG(temperature) AS avg_temp
FROM weather
GROUP BY city
ORDER BY avg_temp DESC
"""

df1 = pd.read_sql(query1, conn)

print("\nHighest Average Temperature:")
print(df1)

# 2. Peak temperature hours
query2 = """
SELECT city,
strftime('%H', timestamp) AS hour,
AVG(temperature) AS avg_temp
FROM weather
GROUP BY city, hour
ORDER BY avg_temp DESC
"""

df2 = pd.read_sql(query2, conn)

print("\nPeak Temperature Hours:")
print(df2)

query3="""
SELECT
    CASE
        WHEN strftime('%m', timestamp) IN ('12','01','02') THEN 'Winter'
        WHEN strftime('%m', timestamp) IN ('03','04','05') THEN 'Spring'
        WHEN strftime('%m', timestamp) IN ('06','07','08') THEN 'Summer'
        ELSE 'Autumn'
    END AS season,

    MAX(temperature) AS max_temp,
    MIN(temperature) AS min_temp

FROM weather

GROUP BY season;
"""
df3 = pd.read_sql(query3, conn)

print("\nExtreme Weather Conditions:")
print(df3)

conn.close()