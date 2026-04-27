# Use the Weather API to fetch temperature for one city and store it in a DataFrame.
# Fetch weather for 3 cities and display City, Temp, Humidity.
# Save weather data to CSV with a timestamp column.
# Rename API response columns to user-friendly names.
# Filter DataFrame to show only cities where temperature > 30°C.

import requests
import pandas as pd
from datetime import datetime
cities=["Multan","Lahore","Islamabad"]
lists=[]
for city in cities:
    params={
        "key": "b91949b8a95b4b52bf7130520262404",
        "q": city
    }
    rest=requests.get("https://api.weatherapi.com/v1/current.json", params)
    # print(rest.json())
    data=rest.json()
    row={
        "city":data["location"]["name"],
        "temp":data["current"]["temp_c"],
        "humidity":data["current"]["humidity"]
    }
    lists.append(row)
# print(lists)
df=pd.DataFrame(lists)
df["timestamp"]=datetime.now()
print(df)
pf=df.loc[(df["temp"]>40)]
print(pf)
df.to_csv("WeatherData.csv")


    # print(city)
    # print(temp)
    # print(humidity)
