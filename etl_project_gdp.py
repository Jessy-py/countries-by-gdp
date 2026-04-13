import requests
from bs4 import BeautifulSoup
import pandas as pd
import sqlite3
import numpy as np



url = "https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"
table_attrib = ["Country", "GDP_USD_millions"]
db_name = 'World_Economies.db'
table_name = 'Countries_by_GDP'
csv_path = "C:\\Users\\CHIOMA\\Desktop\\GDP\\Countries_by_GDP.csv"

def extract(url, table_attrib):
    page = requests.get(url).text
    data = BeautifulSoup(page,'html.parser')
    df = pd.DataFrame(columns=table_attrib)
    tables = data.find_all('tbody')
    rows = tables[2].find_all('tr')
    for row in rows:
        col = row.find_all('td')
        if len(col)!=0:
            if col[0].find('a') is not None and '—' not in col[2]:
                data_dict = {"Country": col[0].a.contents[0],
                             "GDP_USD_millions": col[2].contents[0]}
                df1 = pd.DataFrame(data_dict, index=[0])
                df = pd.concat([df,df1], ignore_index=True)
    return df

def transform(df):
    GDP_list = df["GDP_USD_millions"].tolist()
    GDP_list = [float("".join(x.split(','))) for x in GDP_list]
    GDP_list = [np.round(x/1000,2) for x in GDP_list]
    df["GDP_USD_millions"] = GDP_list
    df = df.rename(columns = {"GDP_USD_millions":"GDP_USD_billions"})
    return df

def load_to_csv(df, csv_path):
    df.to_csv(csv_path, index=False)

def load_to_db(df, sql_connection, table_name):
    print(type(df))
    df.to_sql(table_name, sql_connection, if_exists='replace', index=False)

def run_query(sql_connection, query):
    print ("query")
    output =  pd.read_sql(query, sql_connection)
    print (output)

def logging_progress(message):
    timestamp_format = '%Y-%h-%d-%H:%M:%S'
    now = pd.Timestamp.now()
    timestamp = now.strftime(timestamp_format) 
    with open("etl_log.txt", "a") as log_file:
        log_file.write(f"{timestamp} - {message}\n")


logging_progress('Preliminaries complete. Initiating ETL process')
df = extract(url, table_attrib)

logging_progress('Data extraction complete. Initiating transformation process')
df = transform(df)

logging_progress('Data transformation complete. Initiating load process')
load_to_csv(df, csv_path)

logging_progress('Data load to CSV complete. Initiating load to database process')

sql_connection = sqlite3.connect('World_Economies.db')
load_to_db(df, sql_connection, table_name)

logging_progress('Data load to database complete. Initiating query process')
query = f"SELECT * from {table_name} WHERE GDP_USD_billions >= 100"
run_query(sql_connection, query)

logging_progress('Process Complete.')

sql_connection.close()