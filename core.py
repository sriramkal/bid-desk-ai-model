"""Lane-level competition model.
Bid price p = c + e + m (true cost, cost-estimate error, markup). Shippers split awards by a logit rule
on price and non-price fit (MU, % of price). Each firm type picks its markup as a best response to the
others (iterated on a grid); results are averaged over simulated lanes. Two lane types differ in risk."""
import numpy as np
MU=3.0                      # how much shippers value non-price fit, in % of price
GRID=np.arange(0,30.01,0.1) # markups searched, % of cost
LANES={'low':0.6,'high':1.4} # cost-uncertainty multiplier by lane type (equal volume)
def make_draws(nfirm,n=20000,seed=1):
    rng=np.random.default_rng(seed); d={L:rng.standard_normal((n,nfirm)) for L in LANES}
    d['U']={L:rng.random((n,nfirm)) for L in LANES}; d['V']={L:rng.random(n) for L in LANES}; return d
def bidders(Z,w,L):
    """which firms bid on each lane draw: N = sum of presence weights (randomised to integer), chosen with probability ∝ weight"""
    T=w.sum(); N=np.floor(T)+(Z['V'][L]<T-np.floor(T)); key=np.log(Z['U'][L])/np.maximum(w,1e-9)
    rank=(-key).argsort(1).argsort(1); return rank<N[:,None]
def shares(p,m,q):
    u=(q-p)/MU; u=np.where(m,u,-1e9); u=u-u.max(1,keepdims=True); e=m*np.exp(u); t=e.sum(1,keepdims=True)
    return np.where(t>0,e/np.where(t>0,t,1),0.0)
def lane_profit(Z,firms,mk,L):
    """firms: list of dicts with c (true cost), s (estimate error sd), w (presence), q (service). mk: markup per firm for lane L.
    returns gross profit per firm (E[(p-c)P]) and award share E[P]"""
    sig=np.array([f['s'] for f in firms])*LANES[L]; c=np.array([f['c'] for f in firms])
    w=np.array([f['w'] for f in firms]); q=np.array([f['q'] for f in firms])
    p=c+Z[L]*sig+np.array(mk); m=bidders(Z,w,L); P=shares(p,m,q)
    return ((p-c)*P).mean(0),P.mean(0)
def br_profit_curve(Z,firms,mk,i,L):
    """profit of firm i over GRID markups on lane L, others fixed"""
    sig=np.array([f['s'] for f in firms])*LANES[L]; c=np.array([f['c'] for f in firms])
    w=np.array([f['w'] for f in firms]); q=np.array([f['q'] for f in firms])
    p=c+Z[L]*sig+np.array(mk); oth=[j for j in range(len(firms)) if j!=i]; m=bidders(Z,w,L)
    eo=(m[:,oth]*np.exp((q[oth]-p[:,oth])/MU)).sum(1)
    pi=c[i]+Z[L][:,[i]]*sig[i]+GRID[None,:]; ei=m[:,[i]]*np.exp((q[i]-pi)/MU)
    den=ei+eo[:,None]; return ((pi-c[i])*np.where(den>0,ei/np.where(den>0,den,1),0)).mean(0)
def solve(Z,firms,groups,perlane):
    """groups: list of index lists (symmetric firms). perlane[g]: True if group prices each lane separately.
    returns markups dict L->list"""
    mk={L:[5.0]*len(firms) for L in LANES}
    for it in range(60):
        old={L:list(mk[L]) for L in LANES}
        for g,idx in enumerate(groups):
            i=idx[0]
            curves={L:br_profit_curve(Z,firms,mk[L],i,L) for L in LANES}
            if perlane[g]:
                b={L:GRID[int(np.argmax(curves[L]))] for L in LANES}
            else:
                tot=sum(curves.values()); m=GRID[int(np.argmax(tot))]; b={L:m for L in LANES}
            for L in LANES:
                for j in idx: mk[L][j]=0.5*mk[L][j]+0.5*b[L]
        if max(abs(mk[L][j]-old[L][j]) for L in LANES for j in range(len(firms)))<0.02: break
    return mk
def outcome(Z,firms,groups,perlane):
    mk=solve(Z,firms,groups,perlane); g=np.zeros(len(firms)); a=np.zeros(len(firms))
    for L in LANES:
        gp,sh=lane_profit(Z,firms,mk[L],L); g+=gp/len(LANES); a+=sh/len(LANES)
    return g,a,mk
