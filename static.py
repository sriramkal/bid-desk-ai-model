"""Exhibit 4: what each capability is worth to a firm as more of its competitors adopt it.
Ten identical firms, three bidders per lane today. Profit is gross profit net of bid costs,
compared with every firm working the old way.  Run: python static.py"""
import core
from core import make_draws, outcome

R = 0.25   # share of business re-tendered each year (bid costs are paid on this share)
K = 1.0    # cost of one bid

def run(Z, kind, k, w_auto=0.6, s_rec=2.0):
    """kind: 'auto' (bid automation), 'record' (deep bid record) or 'risk' (price each lane for its risk).
    k: number of the ten firms that have the capability."""
    firms = []
    for i in range(10):
        f = dict(c=0.0, s=6.0, w=0.3, q=0.0)
        if i < k and kind == 'auto':
            f['w'] = w_auto
        if i < k and kind == 'record':
            f['s'] = s_rec
        firms.append(f)
    if 0 < k < 10:
        groups, perlane = [list(range(k)), list(range(k, 10))], [kind == 'risk', False]
    else:
        groups, perlane = [list(range(10))], [kind == 'risk' and k == 10]
    g, a, mk = outcome(Z, firms, groups, perlane)
    cost = lambda i: R * firms[i]['w'] * K * (0.25 if (kind == 'auto' and i < k) else 1.0)
    return [g[i] - cost(i) for i in range(10)]

if __name__ == '__main__':
    Z = make_draws(10, seed=2)
    base = run(Z, 'auto', 0)[0]
    for kind in ['auto', 'record', 'risk']:
        row = []
        for k in range(1, 11):
            p = run(Z, kind, k)
            row.append((k, round(p[0] / base * 100), round(p[-1] / base * 100) if k < 10 else None))
        print(kind, '(firms with it, adopter index, non-adopter index):', row)
