import requests
import pandas as pd
# Store 10 jokes in DataFrame
# Add column for joke length
rest=requests.get("https://official-joke-api.appspot.com/jokes/ten")
data=rest.json()
df=pd.DataFrame(data)
print(df)