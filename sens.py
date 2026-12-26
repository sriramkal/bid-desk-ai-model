"""Nine scenarios around the central case. Run: python sens.py  (or name scenarios as arguments)."""
from dyn import run, TYPES
import json, sys, core
T=[t[0] for t in TYPES]
def summary(o):
    p={t:[r[t]['profit']/o[0][t]['profit']*100 for r in o] for t in T}
    s={t:[r[t]['share']*100 for r in o] for t in T}
    y=[r['year'] for r in o]
    inc_min=min(range(len(y)),key=lambda i:p['Incumbent'][i])
    i29=y.index(2029)
    avgm=lambda r: sum(r[t]['margin_new']*r[t]['award'] for t in T)
    return dict(
      comp_peak=(round(max(p['Compounder'])),y[max(range(len(y)),key=lambda i:p['Compounder'][i])]),
      comp_2036=round(p['Compounder'][-1]),
      inc_min=(round(p['Incumbent'][inc_min]),y[inc_min],'share chg %',round((s['Incumbent'][inc_min]/s['Incumbent'][0]-1)*100)),
      inc_2029=(round(p['Incumbent'][i29]),'share chg %',round((s['Incumbent'][i29]/s['Incumbent'][0]-1)*100)),
      inc_2036=(round(p['Incumbent'][-1]),round((s['Incumbent'][-1]/s['Incumbent'][0]-1)*100)),
      chal_peak=round(max(p['Challenger'])), chal_2036=round(p['Challenger'][-1]),
      sq_min=round(min(p['Squeezed'])), sq_2036=round(p['Squeezed'][-1]),
      ind_margin=(round(avgm(o[0]),2),round(avgm(o[-1]),2)),
      decade_deep=round((sum(r['Incumbent']['profit'] for r in o)/sum(r['Compounder']['profit'] for r in o)-1)*100),
      decade_shallow=round((sum(r['Squeezed']['profit'] for r in o)/sum(r['Challenger']['profit'] for r in o)-1)*100),
      max_markup=round(max(r['max_markup'] for r in o),2))
scen={'base':{}, 'faster diffusion':dict(fast=2026.5,slow=2030.5,buyer=2027.5),
 'slower diffusion':dict(fast=2029.5,slow=2033.5,buyer=2030.5),
 'fewer extra bidders (3 to 4.5)':dict(pres=0.5),
 'buying edge 1%':dict(cadv=1.0),'buying edge 3%':dict(cadv=3.0),
 'less business re-tendered':dict(r0=0.15,r1=0.30),
 'bid cost half':dict(k=0.5),'bid cost double':dict(k=2.0)}
which=sys.argv[1:] or list(scen)
res={}
for nm in which:
    o=run(scen[nm]); res[nm]=summary(o); print(nm,res[nm],flush=True)
    json.dump(o,open(f'run_{nm.split()[0]}_{len(nm)}.json','w'),default=float)
json.dump(res,open('sens_'+'_'.join(w.split()[0] for w in which)+'.json','w'))
