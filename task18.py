import requests
import pandas as pd
# Store 10 jokes in DataFrame
# Add column for joke length
rest=requests.get("https://dog.ceo/api/breeds/list/all")
data=rest.json()
df=pd.DataFrame(data)
print(df)
df=df.reset_index()
print(df)
# df["index"]=["Breed_name"]
df.rename(columns={"index":"Breed_name"}, inplace=True)
print(df)