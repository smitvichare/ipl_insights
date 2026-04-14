import pandas as pd
import os
from sqlalchemy import create_engine
from dotenv import load_dotenv
from pathlib import Path

# This finds the absolute path to your project root
# (Assuming your script is in /scripts and .env is in the root)
BASE_DIR = Path(__file__).resolve().parent.parent
dotenv_path = BASE_DIR / '.env'

load_dotenv(dotenv_path=dotenv_path)
db_password = os.getenv("DB_PASSWORD")

# Using an f-string is safer and cleaner!
if db_password:
    engine = create_engine(f"postgresql://postgres:{db_password}@localhost:5432/ipl_dashboard")
else:
    raise ValueError("DB_PASSWORD not found. Check your .env file location!")
# ----------------------------
# LOAD DATA
# ----------------------------

matches = pd.read_csv("../ipl_insights/data/processed/clean_matches.csv")
deliveries = pd.read_csv("../ipl_insights/data/processed/clean_deliveries.csv")
players = pd.read_csv("../ipl_insights/data/processed/dim_player.csv")
teams = pd.read_csv("../ipl_insights/data/processed/dim_team.csv")

# ----------------------------
# FIX COLUMN NAMES
# ----------------------------

deliveries = deliveries.rename(columns={
    "total_runs": "runs",
    "player_dismissed": "dismissal"
})
# ----------------------------
# LOAD TO POSTGRES
# ----------------------------

matches.to_sql("dim_match", engine, schema="ipl", if_exists="replace", index=False)
deliveries.to_sql("fact_deliveries", engine, schema="ipl", if_exists="replace", index=False)
players.to_sql("dim_player", engine, schema="ipl", if_exists="replace", index=False)
teams.to_sql("dim_team", engine, schema="ipl", if_exists="replace", index=False)

print("✅ Data loaded successfully")
