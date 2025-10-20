# imports
import pandas as pd

# reading csv files
df_transactions = pd.read_csv("transactions23.csv")
df_draftresults = pd.read_csv("draftresults23.csv")


# adding season column
df_transactions['season'] = 2023
df_draftresults['season'] = 2023

# adding transaction id column
df_transactions['id'] = df_transactions.index + 1

# saving new csv files
df_transactions.to_csv("yahooff_transactions23.csv", index=False)
df_draftresults.to_csv("yahooff_draftresults23.csv", index=False)





