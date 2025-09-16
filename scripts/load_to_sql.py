import sqlite3
from pathlib import Path

DB_PATH = Path("db/crypto_data.db")

def save_data_to_db(dataframe, table_name="crypto_prices"):
    connection=sqlite3.connect(DB_PATH)
    dataframe.to_sql(table_name, connection, if_exists="append", index=False)
    connection.close()


if __name__ == "__main__":
    from extract_data import get_crypto_prices, fetch_historical_prices

    crypto_df = get_crypto_prices()
    save_data_to_db(crypto_df)
    print("הנתונים נשמרו בהצלחה למסד הנתונים.")

    historical_df = fetch_historical_prices(coin='bitcoin', currency='usd', days_back=30)
    save_data_to_db(historical_df, table_name="crypto_historical_prices")
    print("הנתונים ההיסטוריים נשמרו בהצלחה למסד הנתונים.")
