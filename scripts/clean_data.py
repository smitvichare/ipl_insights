import pandas as pd

# Load data
matches = pd.read_csv("../ipl_insights/data/raw/matches.csv")
deliveries = pd.read_csv("../ipl_insights/data/raw/deliveries.csv")

# ----------------------------
# CLEAN MATCHES DATA
# ----------------------------

# Remove matches with no result
matches = matches.dropna(subset=["winner"])

# Fill missing values
matches["city"] = matches["city"].fillna("Unknown")
matches["player_of_match"] = matches["player_of_match"].fillna("None")

# Keep only useful columns
matches = matches[[
    "id", "season", "city", "date",
    "team1", "team2", "toss_winner",
    "toss_decision", "winner", "venue"
]]

# Rename for consistency
matches = matches.rename(columns={"id": "match_id"})
deliveries = deliveries.rename(columns={"batter": "batsman"})

# ----------------------------
# CLEAN DELIVERIES DATA
# ----------------------------

# Fill missing dismissal values
deliveries["player_dismissed"] = deliveries["player_dismissed"].fillna("None")

# Convert runs to int
deliveries["total_runs"] = deliveries["total_runs"].astype(int)

# Keep useful columns
deliveries = deliveries[[
    "match_id", "inning", "over", "ball",
    "batsman", "bowler", "total_runs",
    "player_dismissed"
]]

# ----------------------------
# SAVE CLEANED DATA
# ----------------------------

matches.to_csv("../ipl_insights/data/processed/clean_matches.csv", index=False)
deliveries.to_csv("../ipl_insights/data/processed/clean_deliveries.csv", index=False)

print("✅ Data cleaning complete. Files saved in /processed/")
