# Technical supplement: the competition model

The model results in the paper are illustrative scenarios from a simulation. They are not forecasts, and they are not estimated from tender award data, which is not publicly available. This appendix sets out the model so that it can be checked and reproduced.

## 1. Structure

The model has three layers.

1. **Adoption.** Each type of firm, and shippers as a group, adopts AI along an S-shaped (logistic) curve.
2. **Competition on each lane.** Bidders compete on price and non-price fit. Shippers split awards by a logit choice rule, the standard model of price competition among differentiated suppliers (Anderson, de Palma and Thisse 1992). Each bidder's cost estimate carries an error, so the winner tends to be the bidder that underestimated most: the winner's curse (Milgrom and Weber 1982). Each firm sets its markup as a best response to the others, and the model solves for the equilibrium.
3. **Market dynamics.** Each year part of the business is re-tendered. Market share and margin on the book adjust gradually toward the results of the latest tenders.

## 2. Equations

**Bid price.** For firm *i* on a lane: *p*ᵢ = *c*ᵢ + *ε*ᵢ + *m*ᵢ, where *c*ᵢ is the firm's true cost relative to the lane average (0, or −2 for a firm with a buying advantage, in % of cost), *ε*ᵢ is its cost-estimate error, drawn from a normal distribution with mean 0 and standard deviation *σ*ᵢ × *λ*, and *m*ᵢ is the markup it chooses. *λ* is 0.6 on low-risk lanes and 1.4 on high-risk lanes, with equal volume on each.

**Award share.** *s*ᵢ = exp((*q*ᵢ − *p*ᵢ) / *μ*) / Σⱼ exp((*q*ⱼ − *p*ⱼ) / *μ*), summed over the firms bidding on the lane. *q*ᵢ is the firm's non-price advantage, such as service quality, in % of price; it is 0 for every firm in the central case and +3 or −3 for one firm in the service result. *μ* sets how much shippers value non-price fit in general: the larger it is, the less a small price gap decides the award.

**Gross profit per lane.** *π*ᵢ = E\[(*p*ᵢ − *c*ᵢ) × *s*ᵢ\], averaged over cost-estimate errors and over which firms bid.

**Equilibrium.** Each type of firm chooses one markup for all lanes, or one markup per lane type if it prices for risk, to maximize *π*ᵢ given the others' markups. The equilibrium is found by iterating best responses on a grid of 0% to 30% in steps of 0.1 point, using 20,000 simulated lanes per lane type.

**Who bids.** Each firm has a presence weight *w*ᵢ = *w*₀ᵢ × (1 + *A*ᵢ), where *A*ᵢ is its adoption level. The number of bidders on a lane equals the sum of the weights, rounded at random to a whole number, and bidders are drawn in proportion to their weights.

**Learning.** *σ*ᵢ = min(*σ*⁰ᵢ, 6 / √*R*ᵢ), where *R*ᵢ = *A*ᵢ(*t* − 1) × (*H*ᵢ + recorded bids). *H*ᵢ is the firm's past bids on a lane, usable only once it has adopted, and σ⁰ᵢ is its error before adopting AI (5% for firms with deep history, 6% otherwise). Recorded bids accumulate at *A*ᵢ × *w*ᵢ × (1 + 2*B*) per lane per year, where *B* is shippers' adoption level.

**Adoption.** *A*(*t*) = 1 / (1 + exp(−(*t* − *t*ₘᵢᵈ) / *s*)).

**Market dynamics.** Each year a share *r* = 0.25 + 0.25 × *B* of the business is re-tendered; the rest stays with its current holder at the margin it was won on. Market share: *S*ᵢ(*t*) = (1 − *r*) × *S*ᵢ(*t* − 1) + *r* × *a*ᵢ(*t*), where *a*ᵢ is the firm's award share in the current year's tenders. Margin on the book is the volume-weighted average of retained and newly won business: *M*ᵢ(*t*) = \[(1 − *r*) × *S*ᵢ(*t* − 1) × *M*ᵢ(*t* − 1) + *r* × *a*ᵢ(*t*) × *m*ᵢⁿᵉʷ(*t*)\] / *S*ᵢ(*t*), where *m*ᵢⁿᵉʷ is the margin per unit on business won this year. In 2026 both start at the equilibrium of that year.

**Firm profit.** Πᵢ(*t*) = *S*ᵢ(*t*) × *M*ᵢ(*t*) − *r* × *w*ᵢ × *k* × (1 − 0.75 × *A*ᵢ), where *M*ᵢ is margin on the book and *k* is the cost of a bid. Profit is profit on freight the firm competes for, before overheads. Percentage changes compare a firm with itself in 2026.

**Contract length.** A buyer's yearly cost of a contract of length *T* is *K*/*T* + *βv*√*T*, where *K* is the cost of running a tender and *v* is rate volatility. The best length is *T*∗ = (2*K* / *βv*)^(2/3), so cutting *K* by 75% cuts *T*∗ by about 60%, and doubling *v* cuts it by about 37%.

*Why √T, and why a range.* Rates are treated as a random walk, so the expected gap between the contract price and the market price grows with √T, and the buyer’s loss is taken as proportional to that gap. Setting the derivative of K/T + βv√T to zero gives T^(3/2) = 2K/(βv). If the loss instead grows with the square of the gap, the cost becomes K/T + βv²T and the best length follows the familiar square-root rule, T∗ = √(K/(βv²)); a 75% cut in K then shortens contracts by 50%. The paper therefore reports roughly half to 60%. Both versions belong to the contract-length literature that follows Gray (1978), where contracts shorten as contracting gets cheaper or uncertainty rises.

**Results without adoption over time** (Exhibit 4, the winner's curse results, service and lane-type results) use ten identical firms, each bidding on 30% of lanes (three bidders per lane), with a cost-estimate error of 6%. A capability is given to some of the ten firms and the equilibrium is recomputed.

## 3. Parameters and their basis

| Parameter | Central value | Basis |
| --- | --- | --- |
| Serious bidders per lane today | 3 | Assumption from field experience |
| Effect of bid automation | Doubles lanes bid; cost per bid −75% | Assumption; tested with 4.5 bidders per lane instead of 6 |
| Value of non-price fit (*μ*) | 3% of price | Assumption; results also shown at 1% (standard lanes) and 6% (complex business) |
| Cost-estimate error | 6% with no usable record; 6% / √(recorded bids) with one | Assumption; illustrative |
| Spread of risk across lanes | ±40% around the average error | Assumption; tested at ±60% and ±75% |
| Buying advantage of firms with deep assets | 2% of cost | Assumption; tested at 1% and 3% |
| Past bids per lane | 9 (deep assets), 2 (shallow) | Assumption |
| Adoption midpoints | Fast sellers 2028, slow sellers 2032, shippers 2029 | Assumption, consistent with BCG (2026): 13% of large logistics firms see financial results; McKinsey (2026): nearly 90% of shippers use AI somewhere in transportation. Tested 1.5 years earlier and later |
| Business re-tendered each year | 25%, rising to 50% as shippers adopt | Assumption, consistent with shorter air contracts (Xeneta 2026) and Gartner (2026); tested at 15% rising to 30% |
| Cost of a bid | Bidding costs about 10% to 15% of gross profit today | Assumption; tested at half and double |
| Market | 10 firms: 2 compounders, 2 incumbents, 3 challengers, 3 squeezed | Illustrative |

## 4. The winner's curse in the model

The correction for the winner's curse is not imposed. Each bidder's markup is the one that maximizes its expected profit, given competitors' markups and knowing that its own estimate is noisy and that winning usually means it underestimated. Any larger markup would lower its expected profit, so the model already applies the strongest correction a profit-maximizing bidder would choose.

With that correction, the markup rises slightly as the field grows beyond four bidders, from about 8.3% to 8.7% of cost: the cautious bidding that Hong and Shum (2002) found on highway work. The margin the winner keeps still falls, from 5.4% with three bidders to 3.6% with six, because more bidders also mean sharper price competition. In this setting the price the shipper pays falls as bidders are added, whereas Hong and Shum found that on highway work it could rise.

**Scope of risk pricing.** "Pricing each lane for its risk" in the model means one thing only: a firm sets a separate markup for each of the two lane types, which differ in how uncertain costs are, instead of one markup for both. The model does not simulate volume shortfalls, contract non-performance or correlated rate shocks. The gains reported for risk pricing come from this markup differentiation alone.

## 5. Scenario results

The table shows the central case and eight alternative scenarios. The late adopter has deep assets and adopts about four years after its fastest rival. Ratio is its proportional fall in profit divided by its proportional fall in market share, both measured at its worst year for profit. Total profit gap is the late adopter's profit summed over the eleven annual observations from 2026 to 2036, compared with an otherwise identical firm that adopts four years earlier. All results use the volume-weighted book margin described in section 2 and a markup grid of 0% to 30%.

| Scenario | Late adopter: profit at worst | Late adopter: share at that point | Ratio | Total profit gap 2026–2036, deep assets | Total profit gap 2026–2036, shallow assets | Early adopter's peak profit |
| --- | --- | --- | --- | --- | --- | --- |
| Central case | −59% | −17% | 3.5 | 38% | 60% | +21% |
| Faster adoption | −49% | −9% | 5.4 | 42% | 68% | +18% |
| Slower adoption | −61% | −16% | 3.8 | 33% | 54% | +20% |
| 4.5 bidders per lane, not 6 | −44% | −12% | 3.7 | 30% | 49% | +25% |
| Buying advantage 1% | −63% | −19% | 3.3 | 40% | 56% | +21% |
| Buying advantage 3% | −55% | −14% | 3.9 | 36% | 66% | +21% |
| Less business re-tendered | −41% | −11% | 3.7 | 31% | 46% | +15% |
| Bid cost halved | −50% | −17% | 2.9 | 33% | 49% | +19% |
| Bid cost doubled | −82% | −17% | 4.8 | 49% | 98% | +25% |

## 6. What the model does not do

- It is not estimated from award data. The results show direction and rough size, not forecasts for any firm.
- It does not model firms leaving the market, new entrants or mergers.
- It assumes that history kept in spreadsheets becomes usable once a firm adopts AI.
- It uses two lane types and treats lanes as independent, so it ignores learning that carries across similar lanes.
- Profit covers freight a firm competes for, not overheads or other services.

## 7. Settings needed to reproduce the results

- **Adoption curves.** Midpoint and slope *s*: fast sellers 2028 and 1.0 year; slow sellers 2032 and 1.2 years; shippers 2029 and 1.3 years. A firm's history becomes usable with a one-year lag after adoption.
- **Bid costs.** *k* = 1 point of lane value per bid; automation cuts it by 75% at full adoption.
- **Firms.** Two compounders and two incumbents with presence weight 0.40, true cost −2, nine past bids per lane and a 5% error before AI. Three challengers and three squeezed firms with presence weight 0.233, true cost 0, two past bids per lane and a 6% error before AI. Recorded bids since 2026 start at zero.
- **Initial state.** Market shares and margins in 2026 equal the 2026 equilibrium award shares and margins.
- **Who bids.** Firms are drawn without replacement with probability proportional to their presence weights (weighted random sampling), using a fixed set of random draws so that only markups change between iterations. A firm type's award share is the sum of its firms' expected award shares, and that becomes its share of re-tendered business.
- **Solving.** Best responses are found on a grid of markups from 0% to 30% in steps of 0.1 point. Updates are damped by half, and iteration stops when no markup changes by more than 0.02 point, or after 60 rounds. The highest equilibrium markup in any year of any scenario was 16.4%, and 16.7% in the widest lane-risk test, well inside the grid.
- **Random draws.** 20,000 simulated lanes per lane type. Seeds: 1 for the results over time, 2 for the capability results, 4 for the winner's-curse results.
- **Capability results (Exhibit 4).** Ten identical firms with presence weight 0.30, a 6% error and one markup for all lanes. Bid automation raises presence to 0.60 and cuts the cost per bid by 75%. A deep record cuts the error to 2%. Risk pricing allows a separate markup per lane type. Bid costs are paid on 25% of business re-tendered.

The simulation code is in this repository; see README.md for how to reproduce each result. risk.py reproduces the risk-pricing range (lane multipliers 0.6/1.4, 0.4/1.6 and 0.25/1.75).
