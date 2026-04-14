import pandas as pd

# Load cleaned data
matches = pd.read_csv("../ipl_insights/data/processed/clean_matches.csv")
deliveries = pd.read_csv("../ipl_insights/data/processed/clean_deliveries.csv")

# ----------------------------
# DIM_PLAYER
# ----------------------------

players = pd.concat([
    deliveries["batsman"],
    deliveries["bowler"]
]).unique()

dim_player = pd.DataFrame({
    "player_id": range(len(players)),
    "player_name": players
})

# ----------------------------
# DIM_TEAM
# ----------------------------

teams = pd.concat([
    matches["team1"],
    matches["team2"]
]).unique()

dim_team = pd.DataFrame({
    "team_name": teams
})

# ----------------------------
# SAVE
# ----------------------------

dim_player.to_csv("../ipl_insights/data/processed/dim_player.csv", index=False)
dim_team.to_csv("../ipl_insights/data/processed/dim_team.csv", index=False)

print("✅ Dimensions created")
