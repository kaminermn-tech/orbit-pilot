import numpy as np
BASE={'A':8.04,'B':9.97,'V':9.68}
SC={'base':BASE,'+5':{'A':8.45,'B':10.47,'V':10.08},'+10':{'A':8.85,'B':10.97,'V':10.41}}
seq=['A','V','V','B','A','A','V','A','B','V','V','B','V','V','A','A','V','B']
areas={'A':60,'B':72,'V':79}
starts=[0,6,12,18,24]
PLOTM=[1,2,3,4,6,7,8,9,11,12,13,14,16,17,18,19,20,21]

def irr(cf):
    cf=np.asarray(cf,float)
    def npv(r): return sum(c/(1+r)**i for i,c in enumerate(cf))
    grid=np.concatenate([np.linspace(-0.95,-0.01,95),np.linspace(0,0.5,500),np.linspace(0.51,5,450)])
    prev_r=grid[0]; prev=npv(prev_r); roots=[]
    for r in grid[1:]:
        v=npv(r)
        if prev==0 or v==0 or prev*v<0:
            lo,hi=prev_r,r
            for _ in range(80):
                mid=(lo+hi)/2
                if npv(lo)*npv(mid)<=0: hi=mid
                else: lo=mid
            roots.append((lo+hi)/2)
        prev_r,prev=r,v
    if not roots: return None
    r=min(roots,key=abs)
    return (1+r)**12-1

def model(land=23.5, sc='base', sched='10/90', cpm=89500, infra=13.2, mkt=5.5, ovh=1.5,
          reserve=0.07, option=0.4, status=1.0, elec=0.0, plot19=0.0, dep=0.15,
          prof=(0.45,0.25,0.15), verbose=False):
    n=28; rev=np.zeros(n); con=np.zeros(n); landpay=np.zeros(n); oth=np.zeros(n)
    for i,h in enumerate(seq):
        w=i//4; st=starts[w]; price=SC[sc][h]*status
        rev[st]+=price*dep
        for k,sh in enumerate(prof): rev[st+1+k]+=price*sh
        cc=areas[h]*cpm/1e6
        for k,sh in enumerate((0.25,0.30,0.30,0.15)): con[st+k]+=cc*sh
    con*=(1+reserve)
    landpay[0]+=land*{'100%':1.0,'50/50':0.5,'30/70':0.3,'10/90':0.1,'25/75':0.25}[sched]
    rest=land-landpay[0]
    if sched=='50/50': landpay[12]+=rest
    elif sched=='25/75':
        for m in [5,11,17,21]: landpay[m]+=rest/4
    elif sched!='100%':
        for m in PLOTM: landpay[m]+=rest/len(PLOTM)
    for m in range(0,9): oth[m]+=9.2/9
    for m in range(9,21): oth[m]+=4.0/12
    for m in range(0,27): oth[m]+=mkt/27
    for m in range(0,28): oth[m]+=ovh/28
    oth[0]+=option
    if elec: oth[1]+=elec
    if plot19: rev[12]+=plot19
    spend=landpay+con+oth
    pretax=(rev-spend).sum()
    tax=0.15*max(0,pretax)
    net=rev-spend
    net[-1]-=tax
    cum=np.cumsum(net)
    net_peak=-cum.min(); tmin=int(np.argmin(cum))
    gross_peak=np.cumsum(spend)[tmin]
    inv=np.zeros(n); cap=0.
    for t in range(n):
        if net[t]<0: inv[t]+=net[t]; cap+=-net[t]
        else:
            ret=min(cap,net[t]); cap-=ret; inv[t]+=ret; inv[t]+=(net[t]-ret)*0.65
    return dict(rev=rev.sum(),spend=spend.sum(),pretax=pretax,tax=tax,profit=pretax-tax,
                tmin=tmin,net_peak=net_peak,gross_peak=gross_peak,
                irr=irr(net),irr_i=irr(inv),net=net,inv=inv)

for dep in [0.10,0.15,0.20,0.25]:
    r=model(dep=dep)
    print(f"dep={dep:.2f} profit={r['profit']:.2f} netpeak={r['net_peak']:.2f} grosspeak={r['gross_peak']:.2f} tmin={r['tmin']} IRR={r['irr']*100 if r['irr'] is not None else None:.1f} inv={r['irr_i']*100 if r['irr_i'] is not None else None:.1f}")
print("--- 10/90 vs land, +5 ---")
for land in [23.5,17.5,12.2,6.3]:
    r=model(land=land,sc='+5',sched='10/90')
    print(land, round(r['profit'],2), round(r['net_peak'],2), round(r['gross_peak'],2), round((r['irr'] or 0)*100,1))
print("--- package land 6.3, +10 land 17.5 ---")
for land,sc in [(6.3,'base'),(17.5,'+10')]:
    r=model(land=land,sc=sc,sched='10/90')
    print(land,sc,round(r['profit'],2),round(r['net_peak'],2),round((r['irr'] or 0)*100,1))
print("--- max land price search IRR 40% ---")
def solve(sc,sched):
    lo,hi=0.0,40.0
    for _ in range(60):
        mid=(lo+hi)/2
        v=model(land=mid,sc=sc,sched=sched)['irr']
        if v is None or v<0.40: lo=mid
        else: hi=mid
    return (lo+hi)/2
for sched in ['100%','50/50','30/70','10/90']:
    print(sched,[round(solve(sc,sched),2) for sc in ['base','+5','+10']])
