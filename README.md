# Swiggy Restaurant Catalog Decision Pack

**Selected domain:** Online Food Delivery (Swiggy)  
**Project:** Which Cuisines and Price Tiers Drive Orders, and Which Three Cuisines Deserve More Catalog Investment

This project uses the brief's synthetic dataset. It does not contain Swiggy's real restaurant records or performance.

## Setup and run order

Use Python 3.9+ and install the packages in `requirements.txt`:

```bash
python -m pip install -r requirements.txt
python generate_data.py
python code/part_a.py
python code/part_b.py
python code/part_c.py
```

Run every command from the repository root. The scripts regenerate the raw data and all numerical outputs. The generated `data/` folder is intentionally not committed.

## Data-cleaning rationale

- Exact duplicate rows are removed to avoid counting the same listing twice; the first occurrence is retained.
- Defect counts are recorded before replacements so the audit reflects the raw quality problem.
- City and cuisine spelling variants are standardised so equivalent categories are grouped together.
- Noncanonical chain labels are converted to a binary flag so chain share can be calculated consistently.
- Impossible ratings, prices and order counts are replaced with the median of valid values, calculated before any replacements, to reduce sensitivity to extreme typing errors.
- Blank ratings are retained and filled with the observed mean calculated after impossible ratings are corrected, rather than dropping otherwise useful listings.
- Only the eight specified Tier-1 cities are retained because Tier-2 cities are outside this decision's scope.
- Price tiers are derived using the exact cut-offs in the brief so that comparisons are reproducible.

## Fingerprint

```text
restaurants_raw.csv rows = 1665
sum of monthly_orders = 538485
sum of price_for_two = 800700
```

## Repository map

- `generate_data.py`, `helpers.py`: provided data generator and helper functions.
- `code/part_a.py`: cleaning, fingerprint and Part A metrics.
- `code/part_b.py`: cuisine/price-tier aggregation and Welch tests.
- `code/part_c.py`: standardised investment score and sensitivity checks.
- `outputs/`: reproducible result files and CSV tables.
- `docs/`: KPI tree, data dictionary, findings, chart specifications and executive memo.
- `agent/`: agent specification, grounding pack and required run/verification records.

## AI assistance and accountability

An AI assistant helped draft and debug parts of the Python scripts and documentation. The analysis scripts are the source of the committed numerical outputs. Review the code and be prepared to explain each cleaning rule, calculation and test. The Part D baseline run, guided run and verification log must be completed with the actual verbatim replies from two fresh free-tier chat sessions; the repository currently contains explicit placeholders for those user-performed steps.

## Limitations

The dataset is synthetic and represents one monthly snapshot. Results describe the generated sample only. The scoring formula is a decision heuristic, not a causal model or a forecast.
