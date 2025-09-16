import requests
import pandas as pd
from datetime import datetime


def get_crypto_prices(vs_currency='usd', coins=None):
    if(coins is None):
        coins = ['bitcoin', 'ethereum', 'ripple']

    api_url = "https://api.coingecko.com/api/v3/simple/price"
    parameters = {
        'ids': ','.join(coins),
        'vs_currencies': vs_currency,
        'include_last_updated_at': 'true'
    }
    response=requests.get(api_url, params=parameters,verify=False)
    data = response.json()
    print(data)


    result = []
    for coin_name, info in data.items():
        result.append({
            'coin': coin_name,
            'price': info.get(vs_currency, None),
            'last_updated': datetime.fromtimestamp(info['last_updated_at'])
        })
        
    return pd.DataFrame(result)


def fetch_historical_prices(coin='bitcoin', currency='usd', days_back=30):
        url = f"https://api.coingecko.com/api/v3/coins/{coin}/market_chart"
        parameters = {
        'vs_currency': currency,
        'days': days_back,
        'interval': 'daily'
    }
        response = requests.get(url, params=parameters, verify=False)
        result = response.json()
        
        price_list = result['prices']
        
        prices_df = pd.DataFrame(price_list, columns=['timestamp', 'price'])

        prices_df['timestamp'] = pd.to_datetime(prices_df['timestamp'], unit='ms')

        prices_df['coin'] = coin

        return prices_df[['coin', 'price', 'timestamp']]



if __name__ == "__main__":
   crypto_prices= get_crypto_prices()
   df = fetch_historical_prices('ethereum',days_back=30)
   print(crypto_prices)
   print(df.head())



