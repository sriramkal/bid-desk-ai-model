"""Adoption over time (logistic curves) x competition model x gradual share shifts, 2026-2036.
Four firm types: Compounder (deep assets, early), Incumbent (deep, late), Challenger (shallow, early),
Squeezed (shallow, late). Run: python dyn.py  -> base.json"""
from core import *
import json,sys
TYPES=[ # name, n firms, cost adv, base presence, historic record, tacit error, adoption midpoint offset
 ('Compounder',2,-2.0,0.40,9.0,5.0,'fast'),
 ('Incumbent', 2,-2.0,0.40,9.0,5.0,'slow'),
 ('Challenger',3, 0.0,0.70/3,2.0,6.0,'fast'),
 ('Squeezed',  3, 0.0,0.70/3,2.0,6.0,'slow')]
def logistic(t,mid,s): return 1/(1+np.exp(-(t-mid)/s))
def run(P=None,years=range(2026,2037),seed=1,verbose=False):
    P=dict(dict(fast=2028.0,slow=2032.0,buyer=2029.0,sfast=1.0,sslow=1.2,sbuyer=1.3,
                r0=0.25,r1=0.5,k=1.0,kcut=0.75,pres=1.0,cap=2.0,tend=2.0,cadv=2.0,lag=1),**(P or {}))
    groups=[];i=0
    for nm,n,*_ in TYPES: groups.append(list(range(i,i+n))); i+=n
    Z=make_draws(i,seed=seed)
    A=lambda kind,t: logistic(t,P[kind],P['s'+kind])
    newrec={nm:0.0 for nm,*_ in TYPES}; S=None; Mb=None; out=[]
    for t in years:
        B=A('buyer',t); r=P['r0']+(P['r1']-P['r0'])*B; tenders=1+P['tend']*B
        firms=[];perlane=[];info={}
        for nm,n,c,w0,H,tac,sp in TYPES:
            a=A(sp,t); al=A(sp,t-P['lag']); w=w0*(1+P['pres']*a)
            R=al*(H+newrec[nm]); s=min(tac,6/np.sqrt(max(R,1.0)))
            info[nm]=dict(adopt=a,w=w,sigma=s,speed=1+P['cap']*a,bidcost=w*P['k']*(1-P['kcut']*a))
            perlane.append(a>=0.5)
            firms+= [dict(c=-P['cadv'] if c<0 else 0.0,s=s,w=w,q=0.0) for _ in range(n)]
        g,aw,mk=outcome(Z,firms,groups,perlane)
        Snew={nm:aw[idx].sum() for (nm,*_),idx in zip(TYPES,groups)}
        Mnew={nm:g[idx].sum()/max(aw[idx].sum(),1e-9) for (nm,*_),idx in zip(TYPES,groups)}
        if S is None: S=dict(Snew); Mb=dict(Mnew)
        else:
            Snext={k:(1-r)*S[k]+r*Snew[k] for k in S}
            # book margin = volume-weighted mix of retained business (old margin) and newly won business
            Mb={k:((1-r)*S[k]*Mb[k]+r*Snew[k]*Mnew[k])/Snext[k] for k in Mb}; S=Snext
        row=dict(year=t,B=round(B,3),r=round(r,3),max_markup=float(max(max(v) for v in mk.values())))
        for (nm,n,*_),idx in zip(TYPES,groups):
            prof=S[nm]*Mb[nm]-r*n*info[nm]['bidcost']
            row[nm]=dict(share=S[nm],margin_new=Mnew[nm],margin_book=Mb[nm],profit=prof,award=Snew[nm],**info[nm])
        out.append(row)
        for nm,n,c,w0,H,tac,sp in TYPES:   # records accumulate after adoption
            newrec[nm]+=A(sp,t)*tenders*info[nm]['w']
        if verbose: print(t,{k:round(row[k]['profit'],3) for k in Snew})
    return out
if __name__=='__main__':
    o=run(verbose=True); json.dump(o,open('base.json','w'),default=float)
