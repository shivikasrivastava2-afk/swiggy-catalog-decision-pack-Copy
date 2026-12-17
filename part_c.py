import sys
sys.path.insert(0, ".")
import os
import pandas as pd
from helpers import fmt
sys.path.insert(0, "code")
from part_a import clean_data

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = clean_data()
    cuisine = pd.DataFrame({"restaurants": df.groupby("cuisine").size(),
                            "mean_orders": df.groupby("cuisine").monthly_orders.mean(),
                            "mean_rating": df.groupby("cuisine").rating.mean()})
    for col in ["mean_orders", "mean_rating", "restaurants"]:
        cuisine["z_" + col] = (cuisine[col] - cuisine[col].mean()) / cuisine[col].std()
    cuisine["score"] = 0.50*cuisine.z_mean_orders + 0.30*cuisine.z_mean_rating - 0.20*cuisine.z_restaurants
    scores = cuisine[["z_mean_orders", "z_mean_rating", "z_restaurants", "score"]].sort_values("score", ascending=False)
    scores.to_csv("outputs/part_c_scores.csv", index_label="cuisine", float_format="%.4f")
    weights = {"demand": (0.70, 0.20, -0.10), "quality": (0.30, 0.50, -0.20), "headroom": (0.40, 0.20, -0.40)}
    alt = {}
    for name, (a,b,c) in weights.items():
        ranked = cuisine.copy()
        ranked["alt_score"] = a*ranked.z_mean_orders + b*ranked.z_mean_rating + c*ranked.z_restaurants
        alt[name] = list(ranked.sort_values("alt_score", ascending=False).head(3).index)
    base_top = list(scores.head(3).index)
    stable = [x for x in base_top if all(x in alt[name] for name in alt)]
    res = {f"pick_{i+1}": base_top[i] for i in range(3)}
    for i, name in enumerate(base_top): res[f"pick_{i+1}_score"] = scores.loc[name, "score"]
    res["top3_demand"] = "; ".join(alt["demand"])
    res["top3_quality"] = "; ".join(alt["quality"])
    res["top3_headroom"] = "; ".join(alt["headroom"])
    res["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    res["count_stable_in_all_four"] = len(stable)
    with open("outputs/part_c_results.txt", "w") as f:
        for k, v in res.items(): f.write(f"{k} = {fmt(v)}\n")
