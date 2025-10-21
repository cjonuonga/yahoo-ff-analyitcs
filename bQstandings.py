from google.cloud import bigquery
import pandas as pd

client = bigquery.Client('yahoo-fantasy-analytics')

df = pd.read_csv("all_standings.csv")

job = client.load_table_from_dataframe(
    df,
    'yahoo_ff_analytics.standings',
    job_config=bigquery.LoadJobConfig(write_disposition="WRITE_APPEND")
)
job.result()
