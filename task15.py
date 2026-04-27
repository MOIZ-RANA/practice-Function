# Use CoinGecko API to fetch prices for 5 cryptocurrencies and save to DataFrame.
# Add a column showing price category:
# High if > 5000
# Medium if 500–5000
# Low if < 500
# Sort cryptocurrencies by highest price.
# Save crypto prices to CSV with current datetime.
# Compare two API responses and calculate price difference.
import requests
import pandas as pd
lists="Bitcoin,Ethereum,Solana"
params={
    "ids": lists,
    "vs_currencies": "usd" 
}
rest=requests.get("https://api.coingecko.com/api/v3/simple/price", params)
dta=rest.json()
fr=pd.DataFrame(dta)
fr=fr.T.reset_index()
fr.columns=["coin_name","price_usd"]
print(fr)
def function(price):
    if price>5000:
        return "High"
    elif price>=500:
        return "Medium"
    else: return "Low"
fr["category"]=fr["price_usd"].apply(function)
print(fr)
rf=fr.sort_values(by="price_usd", ascending=False)
print(rf)