import requests
import pandas as pd
params={
    "fields": "name,population,region"
}
rest=requests.get("https://restcountries.com/v3.1/all",params)
data=rest.json()
# df=pd.DataFrame(data)
df=pd.json_normalize(data)
# df=df[[
#     "name.common"
#     "population"
#     "region"
# ]]
print(df)