import pandas as pd
import sys
sys.path.append("src/player_valuation")
from groups import CLUB_GROUPS

names = pd.read_csv("data/data.csv", low_memory=False)["current_club_name"].dropna().unique()

for key in ["Leverkusen", "Atlético", "Hilal", "Nassr", "Ahli", "Ittihad", "Shabab", "Galaxy"]:
    matches = [n for n in names if key.lower() in n.lower()]
    print(f"{key!r}: {matches[:8]}")
