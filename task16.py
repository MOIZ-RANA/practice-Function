import requests
import pandas as pd
# Extract Name, Email, Country
# Convert to DataFrame

url = "https://randomuser.me/api/?results=5"
response = requests.get(url)
data = response.json()


df=pd.json_normalize(data["results"])
dfnew=df[[
    "name.first",
    "name.last",
    "location.country",
    "email"

]]

print(dfnew.head(20))
