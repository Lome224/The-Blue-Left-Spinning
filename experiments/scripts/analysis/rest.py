import numpy as np
P=np.load('prep2.npy',allow_pickle=True).item()
TH=-62
def windows(d,lag):
    t,b=d['t'],d['b']; rs=t[1:][(b[:-1]==1)&(b[1:]==0)]; re_=t[1:][(b[:-1]==0)&(b[1:]==1)]
    return [(s+lag,e+lag) for s,e in zip(rs,re_) if s+lag>=0 and e+lag+3<=d['dur']], rs, re_
for n,d in P.items():
    lv=np.convolve(d['rms'],np.ones(50)/50,'same'); tt=np.arange(len(lv))*0.01
    best=(0,0.0)
    for lag in np.arange(0,8.01,0.05):
        rest=np.interp(tt-lag,d['t'],d['b'].astype(float),left=np.nan,right=np.nan); ok=~np.isnan(rest)
        c=np.corrcoef(rest[ok]<0.5,lv[ok])[0,1]
        if c<best[0]: best=(c,lag)
    act=d['rms']>TH
    first=tt[np.argmax(act)]  # first sound in the file
    d['r'],d['lag'],d['first']=best[0],best[1],first
np.save('prep2.npy',P,allow_pickle=True)
for n,d in P.items(): print(f"{n:22s} r {d['r']:5.2f} lag {d['lag']:4.2f}  first sound {d['first']:5.2f}")
