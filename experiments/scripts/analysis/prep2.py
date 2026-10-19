import glob, os, csv, re, subprocess, numpy as np, soundfile as sf, librosa, pyloudnorm as pyln
SR=22050; HOP=0.01; OUT='../../sessions'
def arm(n):
    for k,v in [('mute_','Mute2'),('OneReset','OneReset'),('ResetOnly_','ResetOnly2'),('RingOut_','RingOut2'),('SynthOG_RestLong','Final_restlong'),('Final_Long','Final'),('Final_short','Final_short'),('FullRange','FullRange'),('Gated','NoColl'),
                ('NoGate','NoGate'),('Mute','Mute'),('Pause_Ringout','RingOut'),('Reset_Only','ResetOnly'),('inverted','Inverted')]:
        if n.startswith(k): return v
def lra(f):
    o=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'LRA:\s+([\d.]+) LU',o)[-1])
import sys
P={}
for f in sorted(glob.glob('recordings/*.flac')):
    n=os.path.basename(f)[:-5]; a=arm(n); s=int(n[-1])
    if n in P: continue
    x,sr=sf.read(f); L=pyln.Meter(sr).integrated_loudness(x); x=(x*10**((-27-L)/20)).astype(np.float32)
    h=int(SR*HOP)
    rms=20*np.log10(librosa.feature.rms(y=x,frame_length=1024,hop_length=h)[0]+1e-9)
    env=librosa.onset.onset_strength(y=x,sr=SR,hop_length=h); env=env/env.mean()
    cent=librosa.feature.spectral_centroid(y=x,sr=SR,n_fft=2048,hop_length=h)[0]
    csvp={'Final_short':f'{OUT}/session_restshort_s{s}.csv','Final_restlong':f'{OUT}/session_restlong_s{s}.csv'}.get(a,f'{OUT}/session_long_s{s}.csv')
    r=list(csv.DictReader(open(csvp)))
    t=np.array([float(q['t']) for q in r]); b=np.array([int(q['board']) for q in r])
    P[n]=dict(arm=a,s=s,L=L,rms=rms,env=env,cent=cent,t=t,b=b,dur=len(x)/sr,lra=lra(f))
    print(f"{n:22s} {a:12s} {L:6.1f} LUFS  {len(x)/sr:6.1f}s  session {t[-1]:.1f}s  LRA {P[n]['lra']:.1f}",flush=True)
np.save('prep2.npy',P,allow_pickle=True)
