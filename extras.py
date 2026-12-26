"""Other results quoted in the paper. Run: python extras.py
 - deeper record than rivals; service advantage; standard vs complex lanes;
 - winner's curse by number of bidders; contract length."""
import numpy as np
import core
from core import make_draws, outcome, solve, bidders, shares

R = 0.25
def F():
    return [dict(c=0.0, s=6.0, w=0.3, q=0.0) for _ in range(10)]

def net(g, f, i):
    return g[i] - R * f[i]['w']

if __name__ == '__main__':
    Z = make_draws(10, seed=2)
    f = F(); g0, a0, _ = outcome(Z, f, [list(range(10))], [False]); base = net(g0, f, 0)

    # A record deeper than rivals': you 2% error, rivals 4%
    f = F(); f[0]['s'] = 2.0
    for x in f[1:]: x['s'] = 4.0
    g, a, _ = outcome(Z, f, [[0], list(range(1, 10))], [False, False])
    print('Deeper record (2% vs 4%): you', round(net(g, f, 0) / base * 100), 'rivals', round(net(g, f, 1) / base * 100))

    # Service advantage or gap worth 3% of price, one firm
    for dq in (3.0, -3.0):
        f = F(); f[0]['q'] = dq
        g, a, _ = outcome(Z, f, [[0], list(range(1, 10))], [False, False])
        print('Service', dq, ': profit index', round(net(g, f, 0) / base * 100), 'share index', round(a[0] / a0[0] * 100))

    # Standard vs complex business: margin per unit won, three bidders vs six
    for mu in (1.0, 3.0, 6.0):
        core.MU = mu
        f = F(); g1, a1, _ = outcome(Z, f, [list(range(10))], [False])
        f = F()
        for x in f: x['w'] = 0.6
        g2, a2, _ = outcome(Z, f, [list(range(10))], [False])
        m1, m2 = g1[0] / a1[0], g2[0] / a2[0]
        print('Fit worth', mu, '% of price: margin', round(m1, 2), '->', round(m2, 2), 'change', round((m2 / m1 - 1) * 100), '%')
    core.MU = 3.0

    # Winner's curse: fixed number of bidders, 5% estimate error, one lane type
    core.LANES.clear(); core.LANES['x'] = 1.0
    Zc = make_draws(10, seed=4)
    for N in (3, 4, 5, 6, 8, 10):
        f = [dict(c=0.0, s=5.0, w=N / 10, q=0.0) for _ in range(10)]
        mk = solve(Zc, f, [list(range(10))], [False])
        m = np.array(mk['x']); p = Zc['x'] * 5 + m
        P = shares(p, bidders(Zc, np.array([N / 10] * 10), 'x'), np.zeros(10))
        under = (-(Zc['x'] * 5) * P).sum(1).mean() / P.sum(1).mean()
        kept = (p * P).sum(1).mean() / P.sum(1).mean()
        print('Bidders', N, ': markup', round(m[0], 2), 'winner underestimate', round(under, 2), 'margin kept', round(kept, 2))

    # Contract length: buyer minimises K/T + b*v*sqrt(T)  ->  T* proportional to (K/v)^(2/3)
    T = lambda K, v: (K / v) ** (2 / 3)
    print('Contract length if tendering cost -75%:', round(T(0.25, 1) / T(1, 1), 2), '| if volatility doubles:', round(T(1, 2) / T(1, 1), 2))
    # Alternative: loss grows with the square of the gap -> K/T + b*v^2*T -> square-root rule T* = sqrt(K / (b*v^2))
    T2 = lambda K, v: (K / v ** 2) ** 0.5
    print('Square-root rule, tendering cost -75%:', round(T2(0.25, 1) / T2(1, 1), 2), '| if volatility doubles:', round(T2(1, 2) / T2(1, 1), 2))
