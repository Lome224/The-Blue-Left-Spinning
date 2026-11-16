"""Spectrograms of one pause in four versions (paper Figure 3, Eq. 11).

Usage:
  python3 spectrogram.py SESSION.csv PAUSE_INDEX OUT exhibited.aif ringout.aif mute.aif onereset.aif
Example (Figure 3, second pause of session s1):
  python3 spectrogram.py ../../sessions/session_long_s1.csv 1 figure3 \\
    "../../../final recordings/SynthOG/Normal Rest/rest-normal_SynthOG_s1.aif" \\
    "../../../final recordings/Pause Variants/ring out/rest-normal_RingOut_s1.aif" \\
    "../../../final recordings/Pause Variants/mute/rest-normal_mute_s1.aif" \\
    "../../../final recordings/Pause Variants/one reset/rest-normal_OneReset_s1.aif"
Each recording is aligned to the session by its first sound (first 10 ms frame above -62 dBFS
after scaling to -27 LUFS), as in rest.py.
"""
import sys, csv, subprocess, tempfile, os, numpy as np, soundfile as sf, pyloudnorm as pyln
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.signal import spectrogram
ses, k, out, files = sys.argv[1], int(sys.argv[2]), sys.argv[3], sys.argv[4:8]
names = ['Exhibited (held reset)', 'Ring Out', 'Mute', 'One Reset']
r = list(csv.DictReader(open(ses))); t = np.array([float(q['t']) for q in r]); b = np.array([int(q['board']) for q in r])
ps = t[1:][(b[:-1]==1)&(b[1:]==0)][k]; pe = t[1:][(b[:-1]==0)&(b[1:]==1)][k]; pd_ = pe-ps; pre, post = 6, 5
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9})
fig, ax = plt.subplots(4,1,figsize=(7,7.2),sharex=True,constrained_layout=True)
for a, f, name in zip(ax, files, names):
    w = os.path.join(tempfile.gettempdir(), 'spec.wav')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f,'-ac','1','-ar','22050',w],check=True)
    x, sr = sf.read(w); x = x*10**((-27-pyln.Meter(sr).integrated_loudness(x))/20)
    h = 220; fr = np.lib.stride_tricks.sliding_window_view(np.pad(x,512),1024)[::h]
    off = np.argmax(20*np.log10(np.sqrt((fr**2).mean(1))+1e-9) > -62)*h/sr
    seg = x[int((ps+off-pre)*sr):int((ps+off+pd_+post)*sr)]
    fq, tt, S = spectrogram(seg, sr, nperseg=2048, noverlap=2048-256, window='hann')
    m = a.pcolormesh(tt-pre, fq, 10*np.log10(S+1e-14), shading='auto', cmap='magma', vmin=-110, vmax=-40, rasterized=True)
    a.set_yscale('log'); a.set_ylim(80,6000); a.set_yticks([100,300,1000,3000]); a.set_yticklabels(['100','300','1k','3k'])
    for v in (0, pd_): a.axvline(v, color='#7fdcff', lw=1.3, ls='--')
    a.text(0.005,0.88,name,transform=a.transAxes,fontweight='bold',bbox=dict(fc='white',ec='none',alpha=0.85,pad=1.5)); a.set_ylabel('Hz')
ax[0].text(pd_/2,6900,'machine pause (%.1f s)'%pd_,ha='center',color='#1a6fa0',fontsize=8.5)
ax[-1].set_xlabel('time from start of pause (s)')
fig.colorbar(m,ax=ax,shrink=0.5,pad=0.01).set_label('dB')
fig.savefig(out+'.png',dpi=300); fig.savefig(out+'.pdf')
