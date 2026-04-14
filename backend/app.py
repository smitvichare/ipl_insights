from flask import Flask, jsonify
from flask_cors import CORS
import psycopg2
import os
from dotenv import load_dotenv
from pathlib import Path

# This finds the absolute path to your project root
# (Assuming your script is in /scripts and .env is in the root)
BASE_DIR = Path(__file__).resolve().parent.parent
dotenv_path = BASE_DIR / '.env'

load_dotenv(dotenv_path=dotenv_path)
db_password = os.getenv("DB_PASSWORD")

app = Flask(__name__)
CORS(app)

conn = psycopg2.connect(
    dbname="ipl_dashboard",
    user="postgres",
    password=db_password,
    host="localhost",
    port="5432"
)

# ----------------------------
# TOP BATSMEN API
# ----------------------------
@app.route("/top-batsmen")
def top_batsmen():
    cur = conn.cursor()
    cur.execute("""
        SELECT batsman, SUM(runs)
        FROM ipl.fact_deliveries
        GROUP BY batsman
        ORDER BY SUM(runs) DESC
        LIMIT 10;
    """)
    data = cur.fetchall()
    return jsonify(data)

# ----------------------------
# TOP BOWLERS
# ----------------------------
@app.route("/top-bowlers")
def top_bowlers():
    cur = conn.cursor()
    cur.execute("""
        SELECT bowler, COUNT(*)
        FROM ipl.fact_deliveries
        WHERE dismissal != 'NOT_OUT'
        GROUP BY bowler
        ORDER BY COUNT(*) DESC
        LIMIT 10;
    """)
    return jsonify(cur.fetchall())

# ----------------------------
# TEAM WINS
# ----------------------------
@app.route("/team-wins")
def team_wins():
    cur = conn.cursor()
    cur.execute("""
        SELECT winner, COUNT(*)
        FROM ipl.dim_match
        GROUP BY winner;
    """)
    return jsonify(cur.fetchall())

if __name__ == "__main__":
    app.run(debug=True)
