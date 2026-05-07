import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

class WeatherReporter:

    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)

    def generate_temperature_report(self):

        query = "SELECT * FROM weather"

        df = pd.read_sql(query, self.conn)

        print(df.head())

        avg_temp = df.groupby("city")["temperature"].mean()

        print("\nAverage Temperature:")
        print(avg_temp)

        avg_temp.plot(kind="bar")

        plt.title("Average Temperature by City")

        plt.show()

    def close(self):
        self.conn.close()