import sys; sys.path.insert(0,'.')
import numpy as np
from model import *

def model2(land=23.5, sc='base', sched='10/90', cpm=89200, dep=0.15, prof=(0,0,1),
           Tland=21, **kw):
    rev=np.zeros(N); con=np.zeros(N); landpay=np.zeros(N); oth=np.zeros(N)
    for i,h in enumerate(SEQ):
        w=i//4; st=STARTS[w]; price=SC[sc][h]*kw.get('status',1.0)
        rev[st]+=price*dep
        for k,sh in enumerate(prof): rev[st+1+k]+=price*(1-dep)*sh
        cc=AREA[h]*cpm/1e6
        for k,sh in enumerate((0.25,0.30,0.30,0.15)): con[st+k]+=cc*sh
    con*=1.07
    share={'100%':1.0,'50/50':0.5,'30/70':0.3,'10/90':0.1,'25/75':0.25}[sched]
    landpay[0]+=land*share; rest=land*(1-share)
    if sched=='50/50': landpay[12]+=rest
    elif sched=='25/75':
        for m in [5,11,17,21]: landpay[m]+=rest/4
    elif sched!='100%':
        ms=list(range(1,Tland+1))
        for m in ms: landpay[m]+=rest/len(ms)
    for m in range(0,9): oth[m]+=9.2/9
    for m in range(9,21): oth[m]+=4.0/12
    for m in range(0,27): oth[m]+=5.5/27
    for m in range(0,28): oth[m]+=1.5/28
    oth[0]+=0.4
    spend=landpay+con+oth; net=rev-spend
    pretax=net.sum(); tax=0.15*max(0,pretax); net[-1]-=tax
    cum=np.cumsum(net); npk=-cum.min(); tmin=int(np.argmin(cum))
    inv=np.zeros(N); cap=0.
    for t in range(N):
        if net[t]<0: inv[t]+=net[t]; cap+=-net[t]
        else:
            ret=min(cap,net[t]); cap-=ret; inv[t]+=ret; inv[t]+=(net[t]-ret)*0.65
    return dict(profit=pretax-tax, irr=irr(net), irr_i=irr(inv), netpk=npk,
                gross=np.cumsum(spend)[tmin], tmin=tmin, rev=rev.sum(), net=net)

def solve(sc,Tland,dep,prof,sched='10/90'):
    a,b=0.,60.
    for _ in range(60):
        m=(a+b)/2; v=model2(land=m,sc=sc,sched=sched,dep=dep,prof=prof,Tland=Tland)['irr']
        if v is None or v<.4: a=m
        else: b=m
    return (a+b)/2

doc={'p':{-0.7,6.0,11.8},'irr23':{-.015,.13,.259},'max':{6.3,12.2,17.5}}
best=[]
for T in [6,9,12,15,18,21,24]:
  for dep in [0.05,0.10,0.15,0.20,0.25]:
    for prof in [(0,0,1),(0.3,0.3,0.4),(0.5,0.3,0.2)]:
      r0=model2(sc='base',dep=dep,prof=prof,Tland=T); r5=model2(sc='+5',dep=dep,prof=prof,Tland=T); r10=model2(sc='+10',dep=dep,prof=prof,Tland=T)
      m0=solve('base',T,dep,prof); m5=solve('+5',T,dep,prof); m10=solve('+10',T,dep,prof)
      # score: control points irr at doc max land and profit at 23.5, plus irr at 23.5
      pts=[(r0['irr'],-.015),(r5['irr'],.13),(r10['irr'],.259),
           (model2(land=6.3,sc='base',dep=dep,prof=prof,Tland=T)['irr'],.4),
           (model2(land=12.2,sc='+5',dep=dep,prof=prof,Tland=T)['irr'],.4),
           (model2(land=17.5,sc='+10',dep=dep,prof=prof,Tland=T)['irr'],.4)]
      err=sum((a-b)**2 for a,b in pts if a is not None)
      err+= ((r0['profit']+.7)/10)**2
      best.append((err,T,dep,prof,r0['profit'],r0['irr'],r5['irr'],r10['irr'],m0,m5,m10,r0['netpk']))
best.sort()
for b in best[:15]:
    err,T,dep,prof,p0,i0,i5,i10,m0,m5,m10,npk=b
    print(f"err={err:.4f} T={T} dep={dep} prof={prof} P={p0:.2f} irr23=({i0*100:.1f},{i5*100:.1f},{i10*100:.1f}) max=({m0:.1f},{m5:.1f},{m10:.1f}) netpk={npk:.1f}")
