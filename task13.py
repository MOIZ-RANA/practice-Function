# Write a function get_crypto_price(coin_name) that fetches a crypto’s USD price from CoinGecko
import requests
import pandas as pd
import requests
from datetime import datetime

def get_crypto_price(coin_name):
    # coin_ids="bitcoin,Ethereum,Solana"
    params={
        # "ids":coin_ids,
        "ids":coin_name,
        "vs_currencies": "usd"
    }

    rest=requests.get("https://api.coingecko.com/api/v3/simple/price",params)
    re=rest.json()
    df=pd.DataFrame(re)
    df=df.reset_index()
    df.rename(columns={"Index":"Coin_Name"}, inplace=False)
    print(df)
    df.to_csv("currency.csv")

get_crypto_price("Bitcoin")