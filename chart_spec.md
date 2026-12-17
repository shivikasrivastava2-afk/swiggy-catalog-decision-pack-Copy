# Chart specifications

## 1. Monthly orders by cuisine
- **Question:** Which cuisines contribute the most total orders?
- **Chart:** Sorted horizontal bar chart (comparison).
- **Axes:** Cuisine on Y; total monthly orders (orders/month) on X.
- **Baseline:** Zero, because bar length encodes magnitude and a truncated baseline exaggerates differences.
- **Colour:** One colour family; use distinct category hues only if highlighting selected cuisines. Use a colour-blind-friendly palette, no rainbow.
- **Values:** North Indian 97,609; Fast Food 72,194; Biryani 68,481; South Indian 53,990; Chinese 53,622; Pizza 32,215; Mughlai 24,917; Desserts 21,060; Street Food 20,337; Bakery 16,951; Continental 10,464; Healthy Bowls 8,415.

## 2. Average monthly orders by price tier
- **Question:** Which price tier has the strongest average order volume per listing?
- **Chart:** Sorted column chart (comparison).
- **Axes:** Price tier on X; mean monthly orders per restaurant on Y (orders/restaurant/month).
- **Baseline:** Zero, to preserve honest bar comparisons.
- **Colour:** Ordered saturation from Budget to Luxe; colour-blind-friendly, no rainbow.
- **Values:** Budget 361.4941; Mid 433.1409; Premium 325.3695; Luxe 172.4222.

## 3. Cuisine investment score
- **Question:** Which cuisines score highest after demand, rating and catalog headroom are combined?
- **Chart:** Sorted horizontal bar chart (comparison).
- **Axes:** Cuisine on Y; standardised investment score (unitless) on X.
- **Baseline:** Zero, because positive and negative scores have meaning relative to the average.
- **Colour:** Diverging colour-blind-friendly palette centred at zero; no rainbow.
- **Values:** Biryani 0.8050; South Indian 0.3730; Mughlai 0.2326; Desserts 0.2063; Bakery 0.1634; North Indian 0.0914; Pizza -0.1612; Healthy Bowls -0.2448; Fast Food -0.2628; Street Food -0.2928; Chinese -0.3842; Continental -0.5259.

**Dashboard layout:** Use a tiled layout with the cuisine-order chart as the primary filter for the investment-score chart. Let readers filter by cuisine and price tier; selecting a cuisine should highlight its price-tier performance and score. Avoid floating charts so comparisons remain aligned.
