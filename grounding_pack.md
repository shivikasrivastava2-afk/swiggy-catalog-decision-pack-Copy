# Grounding pack

## Grounding facts

1. The raw extract contains **1,665 rows** (`outputs/fingerprint.txt`).
2. There are **45 duplicate rows** (`outputs/part_a_results.txt`).
3. The cleaned Tier-1 scope contains **1,257 listings** (`outputs/part_a_results.txt`).
4. Tier-1 listings generate **480,255 monthly orders** (`outputs/part_a_results.txt`).
5. Mean clean rating is **4.0872/5** (`outputs/part_a_results.txt`).
6. North Indian leads total orders with **97,609** (`outputs/part_b_results.txt`).
7. Biryani leads average orders per restaurant with **590.3534** (`outputs/part_b_results.txt`).
8. Mid is the leading price tier by mean orders, at **433.1409** (`outputs/part_b_results.txt`).
9. The Premium-versus-Mid test rejects its null at 5%; the displayed one-tailed p-value is **0.0000** (`outputs/part_b_results.txt`).
10. Pizza-versus-Mughlai does not reject its null; p-value **0.4979** (`outputs/part_b_results.txt`).
11. Base-score top three are Biryani (**0.8050**), South Indian (**0.3730**) and Mughlai (**0.2326**) (`outputs/part_c_results.txt`).
12. Only Biryani is stable across all four weight sets (`outputs/part_c_results.txt`).

## Decision guidelines

1. Use total orders to describe category contribution, but use mean orders per restaurant to compare listing-level demand.
2. Read the investment score as a prioritisation heuristic, not a causal estimate.
3. Treat picks that fail the weight-stability check as conditional and validate them with pilots.
4. Do not recommend a cuisine from one metric alone; consider demand, rating, restaurant count and stability together.
5. A non-significant test is not proof of equality.
