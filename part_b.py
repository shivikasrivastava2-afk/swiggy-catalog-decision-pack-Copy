import sys
sys.path.insert(0, ".")
import os
import pandas as pd
from helpers import fmt, welch_test
sys.path.insert(0, "code")
from part_a import clean_data

if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    df, _ = clean_data()
    cuisine = pd.DataFrame({"restaurants": df.groupby("cuisine").size(),
                            "total_orders": df.groupby("cuisine").monthly_orders.sum(),
                            "mean_orders": df.groupby("cuisine").monthly_orders.mean(),
                            "mean_rating": df.groupby("cuisine").rating.mean()}).sort_values("total_orders", ascending=False)
    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine", float_format="%.4f")
    tier = pd.DataFrame({"restaurants": df.groupby("price_tier").size(),
                         "total_orders": df.groupby("price_tier").monthly_orders.sum(),
                         "mean_orders": df.groupby("price_tier").monthly_orders.mean()}).sort_values("mean_orders", ascending=False)
    tier.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier", float_format="%.4f")
    df["cell"] = df["cuisine"] + " | " + df["price_tier"]
    cell = pd.DataFrame({"restaurants": df.groupby("cell").size(),
                         "mean_orders": df.groupby("cell").monthly_orders.mean()})
    cell = cell[cell.restaurants >= 10].sort_values("mean_orders", ascending=False)
    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")

    a1 = welch_test(df.loc[df.price_tier == "Premium", "monthly_orders"], df.loc[df.price_tier == "Mid", "monthly_orders"])
    a2 = welch_test(df.loc[df.cuisine == "Pizza", "monthly_orders"], df.loc[df.cuisine == "Mughlai", "monthly_orders"])
    res = {
        "top_cuisine_by_total_orders": cuisine.index[0], "top_cuisine_total_orders": int(cuisine.iloc[0].total_orders),
        "top_cuisine_by_mean_orders": cuisine.sort_values("mean_orders", ascending=False).index[0],
        "top_cuisine_mean_orders": cuisine.sort_values("mean_orders", ascending=False).iloc[0].mean_orders,
        "top_price_tier_by_mean_orders": tier.index[0],
        "mean_orders_Budget": tier.loc["Budget", "mean_orders"], "mean_orders_Mid": tier.loc["Mid", "mean_orders"],
        "mean_orders_Premium": tier.loc["Premium", "mean_orders"], "mean_orders_Luxe": tier.loc["Luxe", "mean_orders"],
        "cells_with_10_or_more": len(cell), "best_cell": cell.index[0], "best_cell_mean_orders": cell.iloc[0].mean_orders,
    }
    for i, vals in [(1, a1), (2, a2)]:
        for key, val in zip([f"test{i}_mean_a", f"test{i}_mean_b", f"test{i}_t", f"test{i}_df", f"test{i}_p_one_tail"], vals):
            res[key] = val
        res[f"test{i}_reject_h0"] = vals[4] < 0.05
    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in res.items(): f.write(f"{k} = {fmt(v)}\n")
