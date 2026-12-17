# Part B — Where the orders are

North Indian leads by total monthly orders with **97,609**, while Biryani leads by average orders per restaurant with **590.3534**. The rankings differ because total orders combine demand per listing with the number of listings; North Indian has more restaurants (192 versus Biryani's 116).

The **Mid** price tier has the highest average monthly orders (**433.1409**). The strongest cuisine-and-price cell with at least ten restaurants is **Biryani | Mid**, averaging **627.2469** orders per restaurant.

**Test 1 — Premium versus Mid.** H0: mean Premium orders are greater than or equal to mean Mid orders. H1: mean Premium orders are lower than mean Mid orders. At alpha = 0.05, the one-tailed p-value is **0.0000** (unrounded p is below 0.05), so reject H0. A Type I error would mean concluding that Premium restaurants receive fewer orders on average than Mid restaurants when that population difference is not real.

**Test 2 — Pizza versus Mughlai.** H0: mean Pizza orders are greater than or equal to mean Mughlai orders. H1: mean Pizza orders are lower than mean Mughlai orders. The p-value is **0.4979**, so do not reject H0 at alpha = 0.05. This is not proof that Pizza does at least as well as Mughlai, nor proof that the means are equal; the test simply does not provide sufficient evidence for the specified lower-than alternative. A Type II error would mean failing to detect a real lower mean for Pizza when it actually exists.

A lurking variable could be city-level demand: restaurant location mix may influence both observed price tier and orders. The data shows association, not that price causes order volume.
