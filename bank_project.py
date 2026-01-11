import requests
import sqlite3
import pandas as pd
import numpy as np
from bs4 import BeautifulSoup
from datetime import datetime

# ---------------------------------------------------------
# Configuration & Globals
# ---------------------------------------------------------
url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
exchange_rate_csv_path = './exchange_rate.csv'
table_attribs = ['Name', 'MC_USD_Billion']
output_csv_path = './Largest_banks_data.csv'
database_name = 'Banks.db'
table_name = 'Largest_banks'
log_file = 'code_log.txt'

# ---------------------------------------------------------
# ETL Functions
# ---------------------------------------------------------

def log_progress(message):
    ''' Logs the progress of the code at different stages to a file. '''
    timestamp_format = '%Y-%m-%d %H:%M:%S'
    now = datetime.now()
    timestamp = now.strftime(timestamp_format)
    
    with open(log_file, "a") as f:
        f.write(f"{timestamp} : {message}\n")

def extract(url, table_attribs):
    ''' Extracts the top 10 banks by market cap from the URL. '''
    page = requests.get(url).text
    soup = BeautifulSoup(page, 'html.parser')
    
    df = pd.DataFrame(columns=table_attribs)
    
    # Matching your screenshot logic: specific ID search
    heading = soup.find('span', {'id': 'By_market_capitalization'})
    table = heading.find_next('table')
    rows = table.find('tbody').find_all('tr')
    
    for row in rows:
        cols = row.find_all('td')
        if len(cols) > 1:
            # Extract Name (from anchor or text) and Market Cap
            name = cols[1].find_all('a')[1]['title'] if len(cols[1].find_all('a')) > 1 else cols[1].get_text(strip=True)
            mc_usd = float(cols[2].get_text(strip=True))
            
            data_dict = {
                "Name": name,
                "MC_USD_Billion": mc_usd
            }
            
            # Your preferred implementation: pd.concat inside the loop
            df1 = pd.DataFrame(data_dict, index=[0])
            df = pd.concat([df, df1], ignore_index=True)
    
    # Requirement: Return only the top 10
    final_df = df.head(10)
    
    print(final_df)
    return final_df

def transform(df, csv_path):
    ''' Adds GBP, EUR, and INR columns based on exchange rates. '''
    exchange_rate_df = pd.read_csv(csv_path)
    
    # Convert to dictionary for fast lookup
    exchange_rate = exchange_rate_df.set_index('Currency').to_dict()['Rate']
    
    # Vectorized calculation (Your logic)
    df['MC_GBP_Billion'] = [np.round(x * exchange_rate['GBP'], 2) for x in df['MC_USD_Billion']]
    df['MC_EUR_Billion'] = [np.round(x * exchange_rate['EUR'], 2) for x in df['MC_USD_Billion']]
    df['MC_INR_Billion'] = [np.round(x * exchange_rate['INR'], 2) for x in df['MC_USD_Billion']]
    
    print("\nTransformed Data")
    print(df)
    
    return df

def load_to_csv(df, path):
    ''' Saves data to CSV. '''
    df.to_csv(path, index=False)

def load_to_db(df, conn, table_name):
    ''' Saves data to SQLite database. '''
    df.to_sql(table_name, conn, if_exists='replace', index=False)

def run_queries(query_statement, sql_connection):
    ''' Runs a query and prints the output. '''
    print(f"\nExecuting Query:\n{query_statement}")
    try:
        query_output = pd.read_sql(query_statement, sql_connection)
        print(query_output)
    except Exception as e:
        print(f"Query failed: {e}")

# ---------------------------------------------------------
# Main Execution Block
# ---------------------------------------------------------
if __name__ == "__main__":
    
    log_progress("Preliminaries complete. Initiating ETL process")
    
    # 1. Extract
    df = extract(url, table_attribs)
    log_progress("Data extraction complete. Initiating Transformation process")
    
    # 2. Transform
    df = transform(df, exchange_rate_csv_path)
    log_progress("Data transformation complete. Initiating Loading process")
    
    # 3. Load to CSV
    load_to_csv(df, output_csv_path)
    log_progress("Data saved to CSV file")
    
    # 4. Load to Database
    sql_connection = sqlite3.connect(database_name)
    log_progress("SQL Connection initiated")
    
    load_to_db(df, sql_connection, table_name)
    log_progress("Data loaded to Database as a table. Executing queries")
    
    # 5. Run Queries
    run_queries("SELECT * FROM Largest_banks", sql_connection)
    run_queries("SELECT AVG(MC_GBP_Billion) FROM Largest_banks", sql_connection)
    run_queries("SELECT Name FROM Largest_banks LIMIT 5", sql_connection)
    
    # Cleanup
    sql_connection.close()
    log_progress("Server Connection closed")
    log_progress("Process Complete")