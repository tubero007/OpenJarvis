import numpy as np, soundfile as sf, json, re
from kokoro_onnx import Kokoro
import os,sys,parselmouth
from parselmouth.praat import call
EP=sys.argv[1]; B=EP+'/build/'; os.makedirs(B,exist_ok=True)
D=os.path.dirname(os.path.abspath(__file__))+'/models/'
k=Kokoro(D+'kokoro-v1.0.onnx',D+'voices-v1.0.bin')
L=[(l['scene'],l['say'],l['caption'],l['gap'],l['speed'],l['gain']) for l in json.load(open(EP+'/script.json'))]
P=.97; LIVELY=1.45
def lively(a,k):
    """Widen the rises and falls of the voice around its own middle pitch. Same voice, more energy."""
    s=parselmouth.Sound(np.asarray(a,dtype=float),24000); m=call(s,'To Manipulation',.01,65,320); p=call(m,'Extract pitch tier')
    n=call(p,'Get number of points')
    if n<5: return np.asarray(a,dtype=float)
    f=np.array([call(p,'Get value at index',i+1) for i in range(n)]); md=np.median(f)
    call(p,'Formula',f'min(290, max(72, {md}*1.04*(self/{md})^{k}))'); call([p,m],'Replace pitch tier')
    return call(m,'Get resynthesis (overlap-add)').values[0]
ST0=None; ST=k.get_voice_style('am_michael')*.6+k.get_voice_style('am_fenrir')*.4
sr=24000; out=[np.zeros(int(.1*sr))]; t=.1; lines=[]
SAY=json.load(open(EP+'/spoken.json')) if os.path.exists(EP+'/spoken.json') else {}
for sc,sp,cap,gap,spd,gn in L:
    a,_=k.create(sp,voice=ST,speed=spd/P,lang='en-us')
    a=lively(np.asarray(a,dtype=float).squeeze(),LIVELY); a=np.interp(np.arange(0,len(a)-1,P),np.arange(len(a)),a)
    e=np.where(np.abs(a)>.002)[0]; a=a[max(0,e[0]-500):e[-1]+1200]
    a*=.09/np.sqrt((a**2).mean())*gn; a[-600:]*=np.linspace(1,0,600)
    d=len(a)/sr; ws=cap.split(); w=[len(SAY.get(x.strip('*'),x.strip('*')))+1.5 for x in ws]
    c=np.cumsum([0]+w)/sum(w)*(d-.05)
    lines.append(dict(scene=sc,start=t,end=t+d,words=[dict(t=round(t+c[i],3),w=x.strip('*'),k=x[0]=='*') for i,x in enumerate(ws)]))
    out+=[a,np.zeros(int(gap*sr))]; t+=d+gap
T=t+1.3; v=np.concatenate(out); N=int(T*sr); v=np.pad(v,(0,max(0,N-len(v))))[:N]; v*=.8/np.abs(v).max()
import subprocess
sf.write(B+'rv.wav',v,sr,subtype='FLOAT')
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',B+'rv.wav','-af','highpass=f=65,equalizer=f=130:t=q:w=1:g=3,equalizer=f=350:t=q:w=1.2:g=-2.5,equalizer=f=3600:t=q:w=1:g=3,treble=g=2:f=9000,acompressor=threshold=-22dB:ratio=3.5:attack=6:release=90:makeup=5dB,alimiter=limit=0.9:level=0','-ar',str(sr),'-c:a','pcm_f32le',B+'pv.wav'],check=True)
v=sf.read(B+'pv.wav')[0]; v=np.pad(v,(0,max(0,N-len(v))))[:N]; v*=.85/np.abs(v).max()
# original beat, 100 bpm
rng=np.random.default_rng(1); m=np.zeros(N+sr)
def add(b,at,x,g):
    i=int(at*sr); n=min(len(x),len(b)-i)
    if n>0:b[i:i+n]+=x[:n]*g
def tt(d):return np.arange(int(d*sr))/sr
x=tt(.25);kick=np.sin(2*np.pi*(50*x+4*(1-np.exp(-x*30))))*np.exp(-x*16)
x=tt(.06);hat=rng.normal(size=len(x))*np.exp(-x*80)
x=tt(.15);clap=rng.normal(size=len(x))*np.exp(-x*28)
def pl(f,d=.35):
    x=tt(d);return (np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-x*9)
b=.6; roots=[110,87.31,130.81,98]
for i in range(int(T/b)+1):
    r=roots[(i//4)%4]; add(m,i*b,kick if i%2==0 else clap,.5 if i%2==0 else .12)
    add(m,i*b,pl(r),.35)
    for j in(0,.5):add(m,(i+j)*b,hat,.05)
    add(m,(i+.5)*b,pl(r*[4,5,6,5][i%4] if r!=110 else r*[4,4.8,6,4.8][i%4]),.16)
m=m[:N]; m*=.13/np.abs(m).max()*1.6
env=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); m*=1-.5*np.clip(env/.06,0,1)
fx=np.zeros(N+sr)
x=tt(.12);pop=np.sin(2*np.pi*(350*x+2500*x*x))*np.exp(-x*32)
x=tt(.9);ding=(np.sin(2*np.pi*1318*x)+.5*np.sin(2*np.pi*1976*x))*np.exp(-x*5)
seen=set(); st=[]
for l in lines:
    if l['scene'] not in seen: seen.add(l['scene']); st.append(l['start']-.08); add(fx,max(0,l['start']-.08),pop,.28)
[add(fx,max(0,l['start']),ding,.16) for l in lines if 'odd detail' in ' '.join(w['w'] for w in l['words']).lower()]; add(fx,lines[-1]['end']+.1,ding,.14)
mix=v+m+fx[:N]; mix[-int(.4*sr):]*=np.linspace(1,0,int(.4*sr)); mix*=.92/max(.92,np.abs(mix).max())
sf.write(B+'mix.wav',mix,sr); sf.write(B+'voice.wav',v,sr)
st[0]=0; json.dump(dict(T=T,lines=lines,scenes=st),open(B+'t.json','w'))
print(T,[round(s,2) for s in st])
