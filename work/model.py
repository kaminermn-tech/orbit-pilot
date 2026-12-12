import numpy as np
BASE={'A':8.04,'B':9.97,'V':9.68}
SC={'base':BASE,'+5':{'A':8.45,'B':10.47,'V':10.08},'+10':{'A':8.85,'B':10.97,'V':10.41}}
SEQ=['A','V','V','B','A','A','V','A','B','V','V','B','V','V','A','A','V','B']
AREA={'A':60,'B':72,'V':79}
STARTS=[0,6,12,18,24]
PLOTM=[1,2,3,4,6,7,8,9,11,12,13,14,16,17,18,19,20,21]
N=28

def irr(cf):
    cf=np.asarray(cf,float)
    def npv(r): return sum(c/(1+r)**i for i,c in enumerate(cf))
    grid=np.unique(np.concatenate([np.linspace(-0.99,-0.01,197),np.linspace(0,1.0,1001),np.linspace(1.01,10,900)]))
    roots=[]; pr=grid[0]; pv=npv(pr)
    for r in grid[1:]:
        v=npv(r)
        if pv==0 or v==0 or pv*v<0:
            lo,hi=pr,r
            for _ in range(80):
                mid=(lo+hi)/2
                if npv(lo)*npv(mid)<=0: hi=mid
                else: lo=mid
            roots.append((lo+hi)/2)
        pr,pv=r,v
    if not roots: return None
    r=min(roots,key=abs)
    return (1+r)**12-1

def model(land=23.5, sc='base', sched='10/90', cpm=89200, infra=13.2, mkt=5.5, ovh=1.5,
          reserve=0.07, option=0.4, status=1.0, elec=0.0, plot19=0.0, dep=0.15,
          prof=(0.45,0.25,0.15), conprof=(0.25,0.30,0.30,0.15), land_extra=0.0, tax_end=True):
    rev=np.zeros(N); con=np.zeros(N); landpay=np.zeros(N); oth=np.zeros(N)
    for i,h in enumerate(SEQ):
        w=i//4; st=STARTS[w]; price=SC[sc][h]*status
        rev[st]+=price*dep
        for k,sh in enumerate(prof): rev[st+1+k]+=price*(1-dep)*sh
        cc=AREA[h]*cpm/1e6
        for k,sh in enumerate(conprof): con[st+k]+=cc*sh
    con*=(1+reserve)
    dep_share={'100%':1.0,'50/50':0.5,'30/70':0.3,'10/90':0.1,'25/75':0.25}[sched]
    landpay[0]+=land*dep_share
    rest=land*(1-dep_share)
    if sched=='50/50': landpay[12]+=rest
    elif sched=='25/75':
        for m in [5,11,17,21]: landpay[m]+=rest/4
    elif sched!='100%':
        for m in PLOTM: landpay[m]+=rest/len(PLOTM)
    # land_extra: e.g. duties/cadastral included (allocated at t0) or plot19
    landpay[0]+=land_extra
    for m in range(0,9): oth[m]+=9.2/9
    for m in range(9,21): oth[m]+=4.0/12
    for m in range(0,27): oth[m]+=mkt/27
    for m in range(0,28): oth[m]+=ovh/28
    oth[0]+=option
    if elec: oth[1]+=elec
    if plot19: rev[12]+=plot19
    spend=landpay+con+oth
    pretax=(rev-spend).sum()
    net=rev-spend
    tax=0.15*max(0,pretax)
    net[-1]-=tax
    cum=np.cumsum(net)
    net_peak=-cum.min(); tmin=int(np.argmin(cum))
    gross_at_min=np.cumsum(spend)[tmin]
    # gross outflow peak (cumulative spend max) = total spend
    inv=np.zeros(N); cap=0.
    for t in range(N):
        if net[t]<0: inv[t]+=net[t]; cap+=-net[t]
        else:
            ret=min(cap,net[t]); cap-=ret; inv[t]+=ret; inv[t]+=(net[t]-ret)*0.65
    return dict(rev=rev,con=con,land=landpay,oth=oth,spend=spend,net=net,inv=inv,
                rev_sum=rev.sum(),spend_sum=spend.sum(),pretax=pretax,tax=tax,profit=pretax-tax,
                tmin=tmin,net_peak=net_peak,gross_at_min=gross_at_min,
                irr=irr(net),irr_i=irr(inv))

def solve_land(sc,sched,**kw):
    lo,hi=0.0,60.0
    for _ in range(80):
        mid=(lo+hi)/2
        v=model(land=mid,sc=sc,sched=sched,**kw)['irr']
        if v is None or v<0.40: lo=mid
        else: hi=mid
    return (lo+hi)/2
