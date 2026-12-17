# Data dictionary

| Table | Column | Meaning | Unit / allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| restaurants_raw.csv | restaurant_id | Unique listing identifier | Integer ID | Catalog Operations | Duplicate records can inflate counts if IDs/rows are not checked. |
| restaurants_raw.csv | restaurant_name | Restaurant display name | Text | Catalog Operations | Names may be non-unique or inconsistently formatted. |
| restaurants_raw.csv | city | City of listing | 12 canonical cities | Data Operations | 24 raw spellings before standardisation; aliases and case/space variants can split city totals. |
| restaurants_raw.csv | cuisine | Main cuisine | 12 canonical cuisines | Category Strategy | 21 raw spellings before standardisation; variants can fragment cuisine performance. |
| restaurants_raw.csv | price_for_two | Typical price for two | INR | Pricing & Catalog | 13 values exceeded INR 3,000 due to an extra zero; replaced with valid-value median. |
| restaurants_raw.csv | rating | Average customer rating | 0–5 | Customer Experience | 109 blanks and 14 values above 5; blanks were mean-imputed and impossible values median-imputed. |
| restaurants_raw.csv | rating_count | Number of ratings | Count | Customer Experience | Small counts can make a displayed average less reliable than a well-sampled rating. |
| restaurants_raw.csv | monthly_orders | Orders in one month | Orders | Category Analytics | 13 negative values; replaced with valid-value median. A single month may be seasonal. |
| restaurants_raw.csv | is_chain | Chain status | Yes/No, normalised to 1/0 | Partnerships | 89 rows used noncanonical spellings such as yes/Y/no/N; normalised to binary. |

All rows are synthetic. The cleaned analytical scope is the eight Tier-1 cities only.
