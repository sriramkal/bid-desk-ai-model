# Bid desk AI competition model

Simulation code behind the paper "When Everyone Can Bid: AI, Margin Compression, and Competitive Advantage in Freight" (Sriram Kalyanaraman, December 2026).

The model is illustrative. Its parameters are assumptions, anchored to public data where possible, and its results are scenarios under those assumptions, not forecasts. The code is published so that readers can check the results, change the assumptions and rerun them.

This is personal work, and the views in it are the author's own. The model uses only published economics and the assumptions stated here. It contains no employer code, product logic or customer data.

## Requirements
Python 3.9 or later and NumPy (`pip install numpy`).

## Files
| File | What it does | Paper |
|---|---|---|
| `core.py` | Lane-level competition: logit awards, noisy cost estimates (winner's curse), equilibrium markups | All model results |
| `dyn.py` | Adoption over time and market dynamics for four firm types, 2026–2036 | Exhibits 1, 3 and 5 |
| `sens.py` | The central case and eight alternative scenarios | Ranges quoted in the paper |
| `static.py` | Value of each capability as more firms adopt it | Exhibit 4 |
| `risk.py` | Gain from pricing each lane for its risk as lanes differ more (0.6/1.4, 0.4/1.6, 0.25/1.75) | "10% to 49%" in Wave 2 |
| `extras.py` | Deeper record, service advantage, standard vs. complex lanes, winner's curse, contract length | Wave 1 and Wave 2 figures |
| `TECHNICAL_SUPPLEMENT.md` | Full equations, parameters and their basis, scenario table, limits | About the model |
| `results/` | Saved outputs: central case by year (CSV and JSON) and the scenario table | |

## How to run
```
python dyn.py      # central case over time, about 2 minutes
python sens.py     # all nine runs, about 30 minutes
python static.py   # capability values, about 2 minutes
python risk.py     # risk-pricing range, under a minute
python extras.py   # other results, about 2 minutes
```

## Model in brief
- **Bid price:** p = c + e + m. c is true cost relative to the lane average (−2% with a buying advantage), e is the cost-estimate error (normal, sd = sigma × lane risk of 0.6 or 1.4) and m is the markup.
- **Awards:** share_i = exp((q_i − p_i) / MU) / Σ_j exp((q_j − p_j) / MU), with MU = 3 (non-price fit worth about 3% of price). q_i is a firm's non-price (service) advantage, 0 in the central case.
- **Profit per lane:** E[(p − c) × share], averaged over 20,000 simulated lanes per lane type.
- **Equilibrium:** each firm type picks one markup (or one per lane type if it prices for risk) that maximizes its expected profit given the others. It is solved by iterating best responses on a 0–30% grid, damped by half, stopping when no markup moves more than 0.02 point or after 60 rounds. The highest equilibrium markup found is 16.7%, so the grid ceiling never binds.
- **Who bids:** bidders per lane = sum of presence weights w = w0 × (1 + adoption): three today, six once all firms automate.
- **Learning:** sigma = min(sigma before AI, 6 / √(usable recorded bids)).
- **Adoption:** logistic curves with midpoints 2028 (fast sellers), 2032 (slow sellers) and 2029 (shippers).
- **Market dynamics:** a share r = 0.25 + 0.25 × shipper adoption is re-tendered each year. Share S(t) = (1 − r) S(t−1) + r a(t). Book margin is volume-weighted: M(t) = [(1 − r) S(t−1) M(t−1) + r a(t) m_new(t)] / S(t).
- **Firm profit** = share × book margin − bid costs. Profit refers to freight a firm competes for.

## Contract length (Wave 1)
A buyer's yearly cost of a contract of length T is K/T + βv√T, where K is the cost of running a tender and v is rate volatility. Rates are treated as a random walk, so the expected gap between the contract price and the market grows with √T, and the loss is taken as proportional to that gap. Setting the derivative to zero gives T* = (2K / βv)^(2/3). A 75% cut in K shortens the best contract by about 60%, and doubling v shortens it by about 37%.

If the loss instead grows with the square of the gap, the cost is K/T + βv²T and the best length follows the square-root rule, T* = √(K / βv²). A 75% cut in K then shortens contracts by 50%. The paper therefore reports "roughly half to 60%". `extras.py` prints both. Both belong to the contract-length literature that follows Gray (1978, *Journal of Political Economy* 86 (1): 1–18).

## Limits
- Not estimated from award data.
- No entry, exit or mergers.
- Assumes history kept in spreadsheets becomes usable once a firm adopts AI.
- Two lane types, treated as independent.
- Learning counts every recorded bid, won or lost. In practice actual costs are seen only on lanes a firm wins, so this is optimistic unless the record also captures losses and winning prices.
- No algorithmic coordination between bidders: each markup is a one-shot best response.

## Seeds and settings
- Random seeds: 1 for results over time, 2 for capability results (`static.py`), 4 for winner's-curse results (`extras.py`).
- 20,000 simulated lanes per lane type.
- Adoption slopes: 1.0 (fast sellers), 1.2 (slow sellers) and 1.3 (shippers) years.
- Bid cost k = 1 point per bid, cut by 75% at full adoption.
- Deep-asset firms: presence 0.40, true cost −2, nine past bids per lane, 5% error before AI.
- Shallow firms: presence 0.233, true cost 0, two past bids, 6% error.

## License
MIT. See `LICENSE`.
