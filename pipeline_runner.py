from scripts.extract_data import get_crypto_prices
from scripts.extract_data import fetch_historical_prices
from scripts.load_to_sql import save_data_to_db

def run_pipeline():
    df_get_crypto_prices = get_crypto_prices()
    print("Data Fetched")
    df_fetch_historical_prices = fetch_historical_prices()
    print("Data Fetched")
    save_data_to_db(df_get_crypto_prices, table_name="get_crypto_prices")
    print("Data Saved to DB")
    save_data_to_db(df_fetch_historical_prices,table_name="crypto_historical_prices")
    print("Data Saved to DB")

if __name__ == "__main__":
    run_pipeline()
