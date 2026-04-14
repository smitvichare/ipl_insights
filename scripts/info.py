import pandas as pd

matches = pd.read_csv("../ipl_insights/data/processed/clean_matches.csv",keep_default_na=False)
deliveries = pd.read_csv("../ipl_insights/data/processed/clean_deliveries.csv",keep_default_na=False)

print(matches.shape)
print(deliveries.shape)

print(matches.isnull().sum())
print(deliveries.isnull().sum())

