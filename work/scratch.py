import numpy as np

# Prices (M RUB), package averages from docx para 10
P = {'A':8.04,'B':9.97,'V':9.68}
# house sequence per booklet genplan; waves of 4
seq = ['A','V','V','B',  'A','A','V','A',  'B','V','V','B',  'V','V','A','A',  'V','B']
assert len(seq)==18
areas = {'A':60,'B':72,'V':79}
starts = [0,6,12,18,24]

months = list(range(0,28))
def add(arr, m, v):
    if 0 <= m < len(arr): arr[m]+=v

def model(land=23.5, mult=1.0, sched='10/90', cpm=89500, infra=13.2, mkt=5.5, ovh=1.5,
          reserve=0.07, option=0.4, status=1.0, elec=0.0, elec_month=1, plot19=0.0,
          buyer_dep=0.30, buyer_prof=(0.40,0.25,0.05), verbose=False):
    n=28
    rev=np.zeros(n); con=np.zeros(n); landpay=np.zeros(n); costs=np.zeros(n)
    # revenue and construction
    for i,h in enumerate(seq):
        w=i//4; start=starts[w]
        price=P[h]*mult*status
        # buyer receipts: dep at start, then prof months +1,+2,+3
        add(rev,start, price*buyer_dep)
        for k,sh in enumerate(buyer_prof): add(rev,start+1+k, price*sh)
        cc = areas[h]*cpm/1e6
        prof=(0.25,0.30,0.30,0.15)
        for k,sh in enumerate(prof): add(con,start+k, cc*sh)
    con*=(1+reserve)
    # land
    landpay[0]+=land*{'100%':1.0,'50/50':0.5,'30/70':0.3,'10/90':0.1,'25/75':0.25}[sched]
    rest=land - landpay[0]
    if sched=='100%': pass
    elif sched=='50/50': add(landpay,12,rest)
    elif sched=='25/75':
        for m in [5,11,17,21]: add(landpay,m,rest/4)
    else:
        plot_months=[1,2,3,4,6,7,8,9,11,12,13,14,16,17,18,19,20,21]
        for m in plot_months: add(landpay,m,rest/len(plot_months))
    # infra
    for m in range(0,9): add(costs,m,9.2/9)
    for m in range(9,21): add(costs,m,4.0/12)
    # marketing/overhead
    for m in range(0,27): add(costs,m,mkt/27)
    for m in range(0,28): add(costs,m,ovh/28)
    costs+=con
    # electricity capex
    if elec: add(costs,elec_month,elec)
    # option
    if option: add(costs,0,option)
    # plot 19 sale
    if plot19: add(rev,12,plot19)
    # pre-tax profit and tax (cumulative)
    pre = rev - landpay - costs
    cum=np.cumsum(pre)
    tax=np.zeros(n)
    prev=0
    for t in range(n):
        cur=max(0,cum[t])
        tax[t]=0.15*max(0,cur-prev)
        prev=max(prev,cur)
    net = pre - tax
    gross_cum=np.cumsum(landpay+costs)
    netc=np.cumsum(net)
    # IRR monthly -> annual
    def irr(cf):
        cf=np.asarray(cf,dtype=float)
        if not (cf.min()<0 and cf.max()>0): return None
        lo,hi=-0.99,10.0
        def npv(r): return sum(c/(1+r)**i for i,c in enumerate(cf))
        for _ in range(200):
            mid=(lo+hi)/2
            if npv(mid)>0: lo=mid
            else: hi=mid
        return (1+mid)**12-1
    irr_p=irr(net)
    # investor waterfall monthly
    inv=np.zeros(n); cap=0.0
    for t in range(n):
        if net[t]<0:
            inv[t]+=net[t]; cap+=-net[t]
        elif net[t]>0:
            ret=min(cap,net[t]); cap-=ret; inv[t]+=ret
            prof=net[t]-ret
            if prof>0: inv[t]+=prof*0.65
    irr_i=irr(inv)
    return dict(rev=rev.sum(), land=land, con=con.sum(), costs=costs.sum(), pretax=pre.sum(),
                tax=tax.sum(), profit=net.sum(), gross_peak=gross_cum.max(), net_peak=-netc.min(),
                irr=irr_p, irr_i=irr_i, net=net, inv=inv)

for sched in ['100%','50/50','30/70','10/90']:
    r=model(sched=sched)
    print(sched, {k:(round(v,2) if isinstance(v,(int,float,np.floating)) and v is not None else v) for k,v in r.items() if k not in ('net','inv')})
print()
for mult in [1.0,1.05,1.10]:
    r=model(mult=mult,sched='10/90')
    print(mult, round(r['rev'],2), round(r['profit'],2), round(r['gross_peak'],2), round(r['net_peak'],2), round(r['irr']*100,1) if r['irr'] is not None else None, round(r['irr_i']*100,1) if r['irr_i'] is not None else None)
