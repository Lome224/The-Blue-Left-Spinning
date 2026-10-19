import numpy as np
P=np.load('prep2.npy',allow_pickle=True).item()
TH=-62
def rests(d,lag):
    t,b=d['t'],d['b']; rs=t[1:][(b[:-1]==1)&(b[1:]==0)]; re_=t[1:][(b[:-1]==0)&(b[1:]==1)]
    return [(s+lag,e+lag) for s,e in zip(rs,re_) if s+lag>=1 and e+lag+5<=d['dur']]
rows={}
for n,d in P.items():
    lag=d['first']  # independent of the rest pattern: session t=0 = first sound
    r=d['rms']; tt=np.arange(len(r))*0.01; act=r>TH
    fall=[];ret=[];share=[];pre=[]
    for s,e in rests(d,lag):
        i0,i1=int(s*100),int(e*100)
        seg=act[i0:i1]
        # fall: first time after rest start that stays silent for >=0.5 s
        f=np.nan
        for k in range(len(seg)-50):
            if not seg[k:k+50].any(): f=k/100; break
        fall.append(f)
        k=np.argmax(act[i1:i1+500]) if act[i1:i1+500].any() else np.nan
        ret.append(k/100 if k==k else np.nan)
        share.append((~seg).mean())
        pre.append(np.percentile(r[i0-300:i0],90))
    rows[n]=dict(arm=d['arm'],fall=np.array(fall),ret=np.array(ret),share=np.array(share))
    print(f"{n:20s} rests {len(fall):2d}  silent share {100*np.mean(share):5.1f}%  fall median {np.nanmedian(fall):5.2f}s (never {np.isnan(fall).sum()})  return median {np.nanmedian(ret):5.2f}s")
np.save('fall.npy',rows,allow_pickle=True)
