"""Pricing each lane for its risk: the range quoted in the paper (+10% to +49% for the first firm).
Same setup as static.py (ten identical firms, three bidders per lane today, seed 2). The two lane types
are spread further apart in cost uncertainty; each spread keeps the average multiplier at 1.
Run: python risk.py   (under a minute)"""
import core
from core import make_draws
import static

SPREADS = [(0.6, 1.4), (0.4, 1.6), (0.25, 1.75)]   # low-risk / high-risk lane multipliers; (0.6, 1.4) is the central case

if __name__ == '__main__':
    for lo, hi in SPREADS:
        core.LANES = {'low': lo, 'high': hi}
        Z = make_draws(10, seed=2)
        base = static.run(Z, 'risk', 0)[0]      # no firm prices for risk
        first = static.run(Z, 'risk', 1)[0]     # only firm 0 prices for risk
        everyone = static.run(Z, 'risk', 10)[0] # every firm prices for risk
        print(f'Lanes {lo}/{hi}: first firm {100 * (first / base - 1):+.1f}%, '
              f'every firm {100 * (everyone / base - 1):+.1f}% vs. no firm pricing for risk')
