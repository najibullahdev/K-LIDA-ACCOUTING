
import pandas as pd

def parse_csv(path):
    df = pd.read_csv(path)
    tickets = []
    for _, r in df.iterrows():
        tickets.append({
            "username": r["USERNAME"],
            "pnr": r["PNR"],
            "cost": r["COST"],
            "issued_at": r["DATE"]
        })
    return tickets
