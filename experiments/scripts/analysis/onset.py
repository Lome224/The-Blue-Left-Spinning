"""Opening level (paper Eq. 8), cut in a loud passage (Eq. 9) and rise at the start of the pause (Eq. 10).

Uses the frame levels and alignment that prep2.py and rest.py store in prep2.npy, so every
measure in the paper shares one frame level: RMS of the recording scaled to -27 LUFS,
1024-sample frames at 22.05 kHz, every 10 ms, in dBFS (Eq. 1), aligned to its session by
its first sound (first frame above -62 dBFS).

Replaces superseded/open.py, which averaged the first 4 s against the rest and did not match
the paper's definition. Rebuilt 15 Nov 2026; the cut and rise definitions reproduce the
earlier counts (Exhibited 28% cut, 47% rise; Mute 39%; One Reset 50%; Ring Out 29%).
"""
import numpy as np
P=np.load('prep2.npy',allow_pickle=True).item()
TH=-62
ARMS=['Final','Final_short','Final_restlong','RingOut2','Mute2','OneReset','Inverted','ResetOnly2']
def seg(r,a,b): return r[max(int(a*100),0):max(int(b*100),0)]
res={a:dict(O=[],cut=[],rise=[]) for a in ARMS}
for n,d in P.items():
    if d['arm'] not in ARMS: continue
    L=d['rms']; t,b,dur,lag=d['t'],d['b'],d['dur'],d['first']
    rs=t[1:][(b[:-1]==1)&(b[1:]==0)]+lag          # pause starts
    re_=t[1:][(b[:-1]==0)&(b[1:]==1)]+lag         # motion resumes
    Lc=np.maximum(L,TH)                           # gaps below audio rest count as rest
    O=[np.median(seg(Lc,e+1,e+5))-np.median(seg(Lc,e+5,s)) for e,s in zip(re_,rs[1:]) if s<=dur]
    res[d['arm']]['O'].append(np.mean(O))
    starts=[lag]+list(re_)
    for i,ts in enumerate(rs):
        if ts<1 or ts+5>dur: continue
        last=seg(L,ts-1,ts)
        res[d['arm']]['cut'].append(np.median(last)-np.median(seg(L,starts[i]+1,ts-1))>3)
        res[d['arm']]['rise'].append(seg(L,ts,ts+0.6).max()-np.median(last)>6)
print('arm              opening (dB): mean [per session]          cut   rise')
for a in ARMS:
    r=res[a]
    if not r['O']: continue
    print(f"{a:16s} {np.mean(r['O']):5.1f} {np.round(r['O'],1)}   {100*np.mean(r['cut']):3.0f}%  {100*np.mean(r['rise']):3.0f}%")
