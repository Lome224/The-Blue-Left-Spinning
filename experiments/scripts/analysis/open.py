import numpy as np, librosa
P=np.load('prep2.npy',allow_pickle=True).item()
def starts(d,lag):
    t,b=d['t'],d['b']; re_=t[1:][(b[:-1]==0)&(b[1:]==1)]; rs=t[1:][(b[:-1]==1)&(b[1:]==0)]
    return [(e+lag, s+lag) for e,s in zip(re_, rs[1:]) if s+lag<=d['dur']]
arms=['Final','Final_short','Final_restlong','RingOut2','Mute2','OneReset','ResetOnly2','Inverted']
res={a:[] for a in arms}
for n,d in P.items():
    if d['arm'] not in arms: continue
    on=librosa.onset.onset_detect(onset_envelope=d['env'],sr=100,hop_length=1,units='time')
    r=d['rms']; per=[]
    for a,b in starts(d,d['first']):
        first=on[(on>=a)&(on<a+5)]
        k=[(on>=a)&(on<a+4)]; body=(on>=a+4)&(on<b)
        rate_open=((on>=a)&(on<a+4)).sum()/4; rate_body=body.sum()/max(b-a-4,1)
        lv_open=np.mean(r[int(a*100):int((a+4)*100)]); lv_body=np.mean(r[int((a+4)*100):int(b*100)])
        per.append([first[0]-a if len(first) else np.nan, rate_open/max(rate_body,1e-6), lv_open-lv_body])
    res[d['arm']].append(np.nanmean(per,0))
print('arm            first onset after motion (s)   opening/body onset rate   opening minus body level (dB)')
for a in arms:
    v=np.array(res[a]); print(f"{a:15s} {np.round(v[:,0],2)}   {np.round(v[:,1],2)}   {np.round(v[:,2],1)}")
