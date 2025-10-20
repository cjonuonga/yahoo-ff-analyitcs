from google.cloud import bigquery
import pandas as pd

client = bigquery.Client('yahoo-fantasy-analytics')

transactions = ['yahooff_transactions23.csv', 'yahooff_transactions24.csv', 'yahooff_transactions25.csv']
draftresults = ['yahooff_draftresults23.csv', 'yahooff_draftresults24.csv', 'yahooff_draftresults25.csv']


# Creating bigQuery load job for transaction files
for file in transactions:
    df = pd.read_csv(file)
    job = client.load_table_from_dataframe(df, 'yahoo_ff_analytics.transactions',job_config=bigquery.LoadJobConfig(write_disposition="WRITE_APPEND"))
    job.result()


# Creating bigQuery load job for draftresults files
for file in draftresults:
    df = pd.read_csv(file)
    job = client.load_table_from_dataframe(df, 'yahoo_ff_analytics.draftresults', job_config=bigquery.LoadJobConfig(write_disposition="WRITE_APPEND"))
    job.result()





