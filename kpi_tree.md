# KPI tree — Tier-1 monthly orders

- **North Star: total monthly orders = 480,255 orders.** This equals the number of Tier-1 restaurant listings multiplied by average monthly orders per listing: `1,257 × 382.0644 = 480,255` (minor display rounding only).
  - **Restaurant supply — 1,257 listings** (`tier1_rows`). Owner: Catalog Operations. More eligible listings expand the addressable catalog, although low-quality additions can dilute performance.
  - **Average monthly orders per listing — 382.0644** (`mean_monthly_orders`). Owner: Category Growth. Improving discovery and relevance can raise average demand.
  - **Average customer rating — 4.0872 / 5** (`mean_rating_clean`). Owner: Customer Experience. Better restaurant quality can support repeat ordering; aggressive volume tactics could lower satisfaction.
  - **Cuisine mix and price-tier mix** (see Part B tables). Owner: Category Strategy. A balanced mix can match demand across customer needs; overconcentration can reduce choice.
- **Guardrails**
  - Mean rating: `4.0872 / 5`. Owner: Customer Experience. Pursuing orders through poor-fit promotions may reduce satisfaction.
  - Chain share: `245 / 1,257 = 19.49%`. Owner: Catalog Partnerships. Focusing only on large chains may crowd out distinctive independent restaurants.
  - Blank-rating share: `109 / 1,620 = 6.73%`. Owner: Data Quality. Rapid onboarding can increase incomplete listing data and weaken trust in decisions.

This is a **descriptive** KPI tree of what happened in the cleaned synthetic snapshot; Part C adds a prescriptive prioritisation score for catalog investment, not a causal forecast.
