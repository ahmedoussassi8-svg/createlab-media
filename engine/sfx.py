import numpy as np, wave, subprocess, sys
sr=48000; rng=np.random.default_rng(3)
LIB="/root/.claude/skills/synced/2e4fb45f-23d3-4c26-9bdd-6cdd7227da66_f46a789c-e5b2-4e62-8f00-deafd632f546/taqqa-lite/sounds/library/"
def load(n):
    b=subprocess.run(["ffmpeg","-v","error","-i",LIB+n,"-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(b,np.float32).copy(); return x/(np.abs(x).max()+1e-9)
def lp(x,f0,f1):
    n=len(x); f=np.geomspace(f0,f1,n); a=np.exp(-2*np.pi*f/sr); y=np.zeros(n,np.float32); p=0.0
    for k in range(n): p=a[k]*p+(1-a[k])*x[k]; y[k]=p
    return y
_W=None
def whoosh(dur=0.45):
    n=int(sr*dur); y=lp(rng.standard_normal(n).astype(np.float32),250,6000)
    env=np.linspace(0,1,n)**2.4; env[-int(n*0.12):]*=np.linspace(1,0,int(n*0.12))**0.5
    return y*env/(np.abs(y*env).max()+1e-9)
def boom(dur=0.8,f0=62,g=1.0):
    n=int(sr*dur); t=np.arange(n)/sr; f=f0*np.exp(-t*3)+38; ph=2*np.pi*np.cumsum(f)/sr
    s=np.sin(ph)*np.exp(-t*5)*(1-np.exp(-t*500)); c=rng.standard_normal(n)*np.exp(-t*60)*0.25
    return ((s+c)*g).astype(np.float32)
def tick(f=3200,dur=0.05):
    n=int(sr*dur); t=np.arange(n)/sr; return (np.sin(2*np.pi*f*t)*np.exp(-t*90)).astype(np.float32)
def shimmer(dur=1.3):
    n=int(sr*dur); t=np.arange(n)/sr
    return (sum(np.sin(2*np.pi*f*t+i) for i,f in enumerate((1568,2093,2637,3136,4186)))*np.exp(-t*2.6)*(1-np.exp(-t*40))/5).astype(np.float32)
def thump(): return boom(0.35,110,0.6)
import os
if os.path.exists(LIB+"button-click.flac"):
    CLICK=load("button-click.flac"); FLIP=load("page-flip.flac")
else:
    CLICK=None; FLIP=None
def build(D,events,out):
    events=[e for e in events if e[1] is not None]
    buf=np.zeros(int(sr*D)+sr,np.float32)
    for t,s,g in events:
        i=max(0,int(t*sr)); buf[i:i+len(s)]+=s[:len(buf)-i]*g
    buf=buf[:int(sr*D)]; buf=buf/(np.abs(buf).max()+1e-9)*0.7
    pcm=(buf*32767).astype(np.int16)
    with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.stack([pcm,pcm],1).tobytes())
W=whoosh(); WS=whoosh(0.3)
pre=lambda t,s: t-len(s)/sr
# reel 1
B=lambda k:0.048+0.4838*k
ev=[(0.0,thump(),0.5),(B(1),boom(0.6,80,.7),1),(pre(B(5),W),W,.5),(pre(B(9),W),W,.5)]
for k in (9,14,19): ev+= [(B(k)+0.05,thump(),.8),(B(k)+0.1,shimmer(0.8),.25)]
ev+=[(pre(B(24),W),W,.5),(B(24)+1.12,CLICK,.6),(B(28),boom(1.0,55,1),1),(B(28)+0.35,shimmer(),.45)]
build(16.5,ev,'r1_sfx.wav')
# reel 2
B=lambda k:k*0.5455
ev=[(0.0,thump(),.4),(B(1),boom(0.7,70,.8),1),(pre(B(5),WS),WS,.4),(B(7),boom(0.5,90,.6),1)]
for k in (9,14,19): ev+=[(pre(B(k)+0.25,W),W,.35),(B(k)+0.1,FLIP[:int(sr*0.5)],.25)]
ev+=[(B(9)+0.5,FLIP[:int(sr*0.6)],.4),(B(14)+0.6,thump(),1),(B(19)+1.2,tick(2400,0.08),.6),(pre(B(24),W),W,.4),(B(24)+0.55,boom(0.5,85,.6),1),(B(27),boom(1.1,50,1),1),(B(27)+0.75,shimmer(1.6),.5)]
build(17.5,ev,'r2_sfx.wav')
# reel 3
BT=0.46875; B=lambda k:k*BT
hits=[0,4,5,7,11,15,19,23,24,25,27,28.5]
ev=[(B(k),boom(0.45,70,1),.9) for k in hits]
for k in (4,7,11,15,19,23,27): ev+=[(pre(B(k),WS),WS,.35)]
ev+=[(B(9),CLICK,.7),(B(13),tick(),.5),(B(13.5),tick(2600),.4),(B(19)+0.1,FLIP[:int(sr*0.5)],.3),(B(28.5)+0.2,shimmer(),.35)]
build(15.5,ev,'r3_sfx.wav')
print('ok')

# ---- extras v2 ----
def pop(f=900,dur=0.09):
    n=int(sr*dur); t=np.arange(n)/sr; fr=f*np.exp(-t*25)+f*0.5
    return (np.sin(2*np.pi*np.cumsum(fr)/sr)*np.exp(-t*45)).astype(np.float32)
def riser(dur=1.2):
    n=int(sr*dur); y=lp(rng.standard_normal(n).astype(np.float32),400,9000)
    env=np.linspace(0,1,n)**3; return (y*env/(np.abs(y*env).max()+1e-9)).astype(np.float32)
def bed(D,bpm=120,start=0.0,end=None,gain=1.0):
    """light pulse: soft kick on beats, closed hat on offbeats, low pad"""
    end=end or D; out=np.zeros(int(sr*D)+sr,np.float32); bt=60/bpm
    k=boom(0.28,95,0.9); n=int(sr*0.04); hat=(rng.standard_normal(n)*np.exp(-np.arange(n)/sr*120)).astype(np.float32); hat=hat-np.convolve(hat,np.ones(8)/8,'same')
    t=start; i=0
    while t<end:
        j=int(t*sr); out[j:j+len(k)]+=k[:len(out)-j]*0.55
        jh=int((t+bt/2)*sr); out[jh:jh+len(hat)]+=hat[:max(0,len(out)-jh)]*0.18
        t+=bt; i+=1
    tt=np.arange(int(sr*(end-start)))/sr
    pad=sum(np.sin(2*np.pi*f*tt)*0.5 for f in (110,164.8,220))*0.035
    a=int(start*sr); out[a:a+len(pad)]+=pad*np.clip(tt/1.0,0,1)*np.clip((end-start-tt)/1.0,0,1)
    return out[:int(sr*D)]*gain
def build2(D,events,out,bedsig=None):
    events=[e for e in events if e[1] is not None]
    buf=np.zeros(int(sr*D)+sr,np.float32)
    for t,s,g in events:
        i=max(0,int(t*sr)); buf[i:i+len(s)]+=s[:len(buf)-i]*g
    buf=buf[:int(sr*D)]
    if bedsig is not None: buf[:len(bedsig)]+=bedsig[:len(buf)]
    buf=buf/(np.abs(buf).max()+1e-9)*0.72
    pcm=(buf*32767).astype(np.int16)
    with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.stack([pcm,pcm],1).tobytes())
