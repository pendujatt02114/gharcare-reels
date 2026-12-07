#!/usr/bin/env python3
"""Soft instrumental generator. usage: make_music.py REEL_NO out.wav dur cut1,cut2,... (scene start times, sec)
Style/key/tempo rotate with REEL_NO so no two consecutive reels sound alike. Chord changes land on scene cuts."""
import sys, numpy as np
SR=44100
reel=int(sys.argv[1]); out=sys.argv[2]; T=float(sys.argv[3]); cuts=[float(x) for x in sys.argv[4].split(',')]
STYLES=[ # name, scale semitones, bpm, timbre, pad, drone, pattern
 ("kalimba-lullaby",[0,2,4,7,9],84,"kalimba",True,False,[0,1,2,1,3,2,1,2]),
 ("bhupali-pluck",[0,2,4,7,9],72,"string",True,True,[0,2,1,3,2,4,3,1]),
 ("soft-piano",[0,2,4,5,7,9,11],68,"piano",True,False,[0,2,4,2,1,3,2,0]),
 ("flute-dawn",[0,2,4,7,9],76,"string",True,True,[0,1,2,3,2,1,0,1]),
 ("music-box",[0,2,4,7,9],92,"kalimba",False,False,[0,2,1,3,2,4,3,2]),
 ("yaman-evening",[0,2,4,6,7,9,11],66,"string",True,True,[0,2,4,3,1,2,0,1]),
 ("warm-guitar",[0,2,3,5,7,8,10],80,"string",True,False,[0,2,1,3,2,1,4,2]),
 ("glass-chimes",[0,2,4,7,9],88,"piano",True,False,[0,1,3,2,4,3,2,1]),
]
ROOTS=[48,50,52,53,55,57,45,47]  # MIDI C3 D3 E3 F3 G3 A3 A2 B2
PEPPY=[ # flyer styles: faster, brighter, steady rhythm
 ("peppy-kalimba",[0,2,4,7,9],116,"kalimba",True,False,[0,2,1,3,2,4,1,3]),
 ("bright-pop-piano",[0,2,4,5,7,9,11],122,"piano",True,False,[0,2,4,2,3,1,4,2]),
 ("festive-pluck",[0,2,4,7,9],112,"string",True,False,[0,1,3,2,4,2,3,1]),
 ("sunny-chimes",[0,2,4,7,9],126,"piano",False,False,[0,3,1,4,2,3,1,2]),
]
# optional 5th arg "peppy": flyer mode (style rotates over PEPPY by number)
if len(sys.argv)>5 and sys.argv[5]=="peppy":
    st=PEPPY[reel%len(PEPPY)]; root=ROOTS[(reel*5+2)%len(ROOTS)]+12
else:
    st=STYLES[reel%len(STYLES)]; root=ROOTS[(reel*3+1)%len(ROOTS)]
name,scale,bpm,timbre,pad,drone,pattern=st
rng=np.random.default_rng(1000+reel)
n=int(T*SR); L=np.zeros(n); R=np.zeros(n)
def hz(m): return 440*2**((m-69)/12)
def add(sig,t0,pan=0.5,g=1.0):
    i=max(0,int(t0*SR)); j=min(n,i+len(sig))
    if i>=n or j<=i: return
    s=sig[:j-i]*g; L[i:j]+=s*(1-pan); R[i:j]+=s*pan
def tone(f,d,tim):
    t=np.arange(int(d*SR))/SR; y=np.zeros_like(t)
    if tim=="kalimba":
        for h,a,dec in [(1,1,3.5),(2.76,.35,7),(5.4,.12,12)]: y+=a*np.sin(2*np.pi*f*h*t)*np.exp(-dec*t)
    elif tim=="piano":
        for h in range(1,7): y+=np.sin(2*np.pi*f*h*t+rng.random())/(h**1.4)*np.exp(-(1.8+h*1.1)*t)
    else: # string pluck
        for h in range(1,9): y+=np.sin(2*np.pi*f*h*(1+0.0004*h)*t)/(h**1.2)*np.exp(-(1.5+h*1.6)*t)
    a=np.minimum(1,t/0.006); return y*a
def padtone(f,d):
    t=np.arange(int(d*SR))/SR; y=0
    for det in (-0.004,0,0.004):
        for h,a in ((1,1),(2,.4),(3,.2)): y=y+a*np.sin(2*np.pi*f*h*(1+det)*t)
    env=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.5); return y*env/6
beat=60/bpm; step=beat/2
bounds=cuts+[T]
# chord roots by scale degree per scene (I, vi/IV, V, ...): walk through scale degrees
prog=[0,3,1,4,2,0][reel%1:]+[0]*6
for si in range(len(cuts)):
    t0,t1=bounds[si],bounds[si+1]; deg=prog[si]
    chord=[scale[(deg+k)%len(scale)]+12*((deg+k)//len(scale)) for k in (0,2,4)]
    bass=root-12+chord[0]
    add(tone(hz(bass),min(3.5,t1-t0),"piano"),t0,0.5,0.55)
    if pad:
        for c in chord: add(padtone(hz(root+c),t1-t0+1.5),t0,0.5,0.22)
    if drone:
        add(padtone(hz(root-12),t1-t0+1.5),t0,0.5,0.25); add(padtone(hz(root-5),t1-t0+1.5),t0,0.5,0.15)
    k=0; t=t0+beat*0.0
    while t<t1-0.3:
        idx=pattern[k%len(pattern)]; note=root+12+chord[idx%3]+(12 if idx>=3 else 0)
        if rng.random()>0.12:  # tiny humanisation, occasional rest
            add(tone(hz(note),1.6,timbre),t+rng.normal(0,0.006),0.3+0.4*rng.random(),0.35+0.1*rng.random())
        t+=step; k+=1
if len(sys.argv)>5 and sys.argv[5]=="peppy":  # light shaker + soft kick for bounce
    hat=rng.normal(0,1,int(0.04*SR))*np.exp(-np.arange(int(0.04*SR))/SR*90); hat=np.diff(hat,prepend=0)
    kt=np.arange(int(0.18*SR))/SR; kick=np.sin(2*np.pi*(55+90*np.exp(-kt*30))*kt)*np.exp(-kt*18)
    t=0.0; k=0
    while t<T-0.2:
        add(hat,t,0.65,0.10 if k%2 else 0.05)
        if k%4==0: add(kick,t,0.5,0.45)
        t+=step; k+=1
# reverb (synthetic IR) + soft lowpass
ir_n=int(1.8*SR); ir=rng.normal(0,1,ir_n)*np.exp(-3.2*np.arange(ir_n)/SR)*0.04
def rev(x):
    nfft=1<<int(np.ceil(np.log2(len(x)+ir_n))); y=np.fft.irfft(np.fft.rfft(x,nfft)*np.fft.rfft(ir,nfft),nfft)[:len(x)]
    return x*0.75+y
L=rev(L); R=rev(R)
fade=np.minimum(1,np.arange(n)/SR/1.0)*np.minimum(1,(n-np.arange(n))/SR/1.8)
m=np.stack([L*fade,R*fade],1); m/=max(1e-9,np.abs(m).max()); m*=0.5
import wave
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
print(f"music style={name} root_midi={root} bpm={bpm} timbre={timbre} pad={pad} drone={drone}")
