# Part C — Catalog investment recommendation

Using the pinned score `0.50 × z_mean_orders + 0.30 × z_mean_rating − 0.20 × z_restaurants`, recommend additional catalog investment in:

1. **Biryani** — mean orders **590.3534**, mean rating **4.1004**, **116** restaurants, score **0.8050**.
2. **South Indian** — mean orders **442.5410**, mean rating **4.1838**, **122** restaurants, score **0.3730**.
3. **Mughlai** — mean orders **332.2267**, mean rating **4.2032**, **75** restaurants, score **0.2326**.

Biryani is the only pick that remains in the top three under all three alternative weighting sets. South Indian and Mughlai are not stable across every weighting scenario, so treat their expansion as conditional pilots and validate city-level demand before scaling.

Desserts ranks fourth at **0.2063**, only **0.0263** below Mughlai; this narrow gap means the third position is sensitive to modelling choices. The score is an association-based prioritisation tool, not proof that adding listings causes more orders. The dataset is a single synthetic monthly snapshot, so it cannot show seasonality, repeat behaviour or changes over time.
