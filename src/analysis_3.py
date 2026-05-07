import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# Connect to SQLite database
conn = sqlite3.connect("D:\Project\weather-pipeline\database\weather.db")

# SQL Query
query = """
SELECT humidity, rainfall
FROM weather
WHERE rainfall IS NOT NULL
"""

# Load data into DataFrame
df = pd.read_sql(query, conn)

# Close connection
conn.close()

# Check if data exists
if df.empty:
    print("No rainfall data available.")
    exit()

# Calculate correlation
correlation = df['humidity'].corr(df['rainfall'])

print("\nHumidity vs Rainfall Correlation Analysis")
print("-" * 45)

print(f"Correlation Coefficient: {correlation:.2f}")

# Interpretation
if correlation > 0.7:
    print("Strong positive correlation between humidity and rainfall.")

elif correlation > 0.3:
    print("Moderate positive correlation between humidity and rainfall.")

elif correlation > 0:
    print("Weak positive correlation between humidity and rainfall.")

elif correlation < 0:
    print("Negative correlation between humidity and rainfall.")

else:
    print("No correlation found.")

# Scatter Plot
plt.scatter(df['humidity'], df['rainfall'])

plt.title("Humidity vs Rainfall")

plt.xlabel("Humidity (%)")

plt.ylabel("Rainfall (mm)")

plt.grid(True)

plt.show()