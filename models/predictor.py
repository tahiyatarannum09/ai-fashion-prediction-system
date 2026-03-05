import pandas as pd

def predict_hero_product():
    df = pd.read_csv("data/products.csv")
    df["demand_score"] = (
        df["trend_score"] * 0.5 +
        df["engagement"] * 0.3 +
        df["fabric_score"] * 0.2
    )
    hero = df.sort_values("demand_score", ascending=False).iloc[0]
    return hero
