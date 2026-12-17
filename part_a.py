import sys
sys.path.insert(0, ".")
import os
import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]

def clean_data():
    df = load_csv("data/restaurants_raw.csv")
    raw_rows = len(df)
    fingerprint = [f"restaurants_raw.csv rows = {raw_rows}",
                   f"sum of monthly_orders = {int(df['monthly_orders'].sum())}",
                   f"sum of price_for_two = {int(df['price_for_two'].sum())}"]
    os.makedirs("outputs", exist_ok=True)
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint) + "\n")
    dup = df.duplicated().sum()
    df = drop_exact_duplicates(df)
    blank_rating = int(df["rating"].isna().sum())
    impossible_rating = int((df["rating"] > 5).sum())
    impossible_price = int((df["price_for_two"] > 3000).sum())
    negative_orders = int((df["monthly_orders"] < 0).sum())
    city_before = count_distinct(df["city"])
    cuisine_before = count_distinct(df["cuisine"])
    invalid_chain_spellings = int((~df["is_chain"].isin(["Yes", "No"])).sum())
    with open("outputs/data_quality_audit.txt", "w") as audit:
        audit.write(f"invalid_chain_spellings = {invalid_chain_spellings}\n")

    def clean_city(x):
        s = str(x).strip().lower()
        synonyms = {"bangalore": "Bengaluru", "new delhi": "Delhi", "bombay": "Mumbai",
                    "calcutta": "Kolkata", "madras": "Chennai"}
        return synonyms.get(s, s.title())

    def clean_cuisine(x):
        s = str(x).strip().lower().replace("-", " ")
        if s == "fastfood":
            s = "fast food"
        return s.title()

    def clean_chain(x):
        return 1 if str(x).strip().lower() in ("yes", "y") else 0

    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)

    med_rating = df.loc[df["rating"] <= 5, "rating"].median()
    med_price = df.loc[df["price_for_two"] <= 3000, "price_for_two"].median()
    med_orders = df.loc[df["monthly_orders"] >= 0, "monthly_orders"].median()
    df.loc[df["rating"] > 5, "rating"] = med_rating
    df.loc[df["price_for_two"] > 3000, "price_for_two"] = med_price
    df.loc[df["monthly_orders"] < 0, "monthly_orders"] = med_orders
    mean_rating_observed = df["rating"].mean()
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    distinct_city_after = count_distinct(df["city"])
    distinct_cuisine_after = count_distinct(df["cuisine"])
    tier2_rows = int((~df["city"].isin(TIER1)).sum())
    df = df[df["city"].isin(TIER1)].copy()
    df["price_tier"] = df["price_for_two"].map(
        lambda x: "Budget" if x < 300 else ("Mid" if x < 600 else ("Premium" if x < 1000 else "Luxe")))

    results = {
        "raw_rows": raw_rows, "duplicate_rows": int(dup), "rows_after_dedupe": len(df) + tier2_rows,
        "blank_rating": blank_rating, "impossible_rating": impossible_rating,
        "impossible_price": impossible_price, "negative_orders": negative_orders,
        "distinct_city_spellings_before": city_before, "distinct_cuisine_spellings_before": cuisine_before,
        "distinct_city_after": distinct_city_after, "distinct_cuisine_after": distinct_cuisine_after,
        "median_valid_rating": med_rating, "median_valid_price": med_price, "median_valid_orders": med_orders,
        "mean_rating_observed": mean_rating_observed, "tier1_rows": len(df), "tier2_rows_excluded": tier2_rows,
        "chain_restaurants": int(df["is_chain"].sum()),
        "tier_Budget": int((df.price_tier == "Budget").sum()), "tier_Mid": int((df.price_tier == "Mid").sum()),
        "tier_Premium": int((df.price_tier == "Premium").sum()), "tier_Luxe": int((df.price_tier == "Luxe").sum()),
        "total_monthly_orders": int(df.monthly_orders.sum()), "mean_monthly_orders": df.monthly_orders.mean(),
        "mean_rating_clean": df.rating.mean(),
    }
    return df, results

if __name__ == "__main__":
    df, results = clean_data()
    with open("outputs/part_a_results.txt", "w") as f:
        for k, v in results.items():
            f.write(f"{k} = {fmt(v)}\n")
