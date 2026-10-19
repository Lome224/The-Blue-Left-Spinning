import glob,os,numpy as np,soundfile as sf,pyloudnorm as pyln
P=np.load('prep2.npy',allow_pickle=True).item()
def runs(d,lag,trim=1.0):
    t,b=d['t'],d['b']; rs=t[1:][(b[:-1]==1)&(b[1:]==0)]; re_=t[1:][(b[:-1]==0)&(b[1:]==1)]
    R=[(0.0,rs[0])]+[(e,s) for e,s in zip(re_,rs[1:])]
    return [(a+lag+trim,c+lag-trim) for a,c in R if c+lag-trim<=d['dur']]
out={}
for f in sorted(glob.glob('recordings/*.flac')):
    n=os.path.basename(f)[:-5]; d=P[n]
    x,sr=sf.read(f); m=pyln.Meter(sr,block_size=0.4); x=x*10**((-27-d['L'])/20)
    st=[];ph=[];phsd=[]
    for a,c in runs(d,d['first']):
        vals=[]
        for u in np.arange(a,c-3,0.5):
            seg=x[int(u*sr):int((u+3)*sr)]
            l=m.integrated_loudness(seg) if np.abs(seg).max()>0 else -np.inf
            vals.append(l)
        vals=np.array(vals); st+=list(vals)
        ok=vals[vals>-70]
        ph.append(np.mean(ok) if len(ok) else np.nan)
    st=np.array(st); st=st[st>-70]; rel=10*np.log10(np.mean(10**(st/10)))-20; st=st[st>rel]
    lra=np.percentile(st,95)-np.percentile(st,10)
    ph=np.array(ph)
    out[n]=dict(arm=d['arm'],lra_run=lra,phrase_sd=np.nanstd(ph,ddof=1),silent_running=np.mean(np.array([v for v in st])<-60))
    print(f"{n:20s} {d['arm']:12s} file LRA {d['lra']:5.1f}  LRA inside phrases {lra:5.1f}  SD of phrase loudness {np.nanstd(ph,ddof=1):5.1f} LU",flush=True)
np.save('dyn.npy',out,allow_pickle=True)
