"""Original procedural score and Foley, 48 kHz stereo. No sample libraries."""
from pathlib import Path
from math import pi,tau,sin,cos
import sys,wave
import numpy as np
rate=48000
def mix(name,path):
 dur=24 if name=='intro' else 10
 n=rate*dur
 y=np.zeros((n,2)); rng=np.random.default_rng(816)
 def grid(d):return np.arange(int(rate*d))/rate
 def add(s,v,level,pan=0):
  start=int(s*rate);a=max(-start,0);i=max(start,0);j=min(start+len(v),n)
  if j>i:
   w=v[a:a+j-i]*level
   y[i:j,0]+=w*np.sqrt(1-pan);y[i:j,1]+=w*np.sqrt(1+pan)
 def note(s,m,l=.1,d=1.25,pan=0,shape='key'):
  t=grid(d); f=440*2**((m-69)/12); a=tau*f*t
  env=(1-np.exp(-t*225))*np.minimum(1,(d-t)*19)
  if shape=='pad':
   v=(np.sin(a)+.42*np.sin(a*1.0036)+.26*np.sin(a*2.001)+.12*np.cos(3*a))*.77
   env=np.sin(np.pi*t/d)**.93
  elif shape=='pluck':
   v=np.sin(a)+.41*np.sin(a*2+.41)*np.exp(-5*t)+.21*np.sin(3*a+.22)*np.exp(-8*t)+.11*np.sin(a*4.009)*np.exp(-9*t)
   env*=np.exp(-6*t/d)
  elif shape=='bell':
   v=np.sin(a)+.27*np.sin(a*2.019)*np.exp(-4*t)+.15*np.sin(a*3.99)*np.exp(-9*t)
   env*=np.exp(-4*t/d)
  elif shape=='bass':
   v=np.tanh(.8*np.sin(a+.2*np.sin(2*a))+.35*np.sin(a*2))
   env*=np.exp(-3.1*t/d)
  else:
   v=np.sin(a)+.28*np.sin(2.002*a+.07)*np.exp(-1.6*t)+.12*np.sin(a*3.006+.12)*np.exp(-3*t)+.084*np.sin(a*4.02)*np.exp(-6*t)
   env*=np.exp(-4.1*t/d)
  add(s,v*env,l,pan)
 def noise(s,d,v,lo,hi,p=0,shape='hit'):
  t=grid(d);q=np.fft.rfftfreq(len(t),1/rate)
  band=(1-np.exp(-(q/lo)**2))*np.exp(-(q/hi)**2)
  data=np.fft.irfft(np.fft.rfft(rng.standard_normal(len(t)))*band,n=len(t))
  data/=np.std(data)+1e-10
  env=np.sin(pi*t/d)**1.32 if shape=='wind' else np.exp(-7*t/d)*(1-np.exp(-t*4200))
  add(s,data*env,v,p)
 def kick(s,v=.24):
  t=grid(.5);add(s,np.sin(tau*(48*t+2.67*(1-np.exp(-47*t))))*np.exp(-11*t)*(1-np.exp(-t*480)),v)
  noise(s,.043,v*.17,2100,6500)
 def snap(s,v=.11):
  for h in [0,.009,.019]:noise(s+h,.17,v*.76,1250,5800,h*21-.2)
  note(s,53,v*.56,.16,.03,'pluck')
 def kit(s,beat,amt,fill=1):
  kick(s,.27*amt);kick(s+2*beat,.21*amt)
  snap(s+beat,.125*amt);snap(s+beat*3,.14*amt)
  for k in range(8):noise(s+k*beat/2,.096 if k%2 else .055,amt*(.049 if k%2 else .028),6500,12800,.35*(-1)**k)
  if fill:kick(s+beat*2.75,.13*amt)
 def chord(s,notes,d,v,shape='pad'):
  for j,k in enumerate(notes):note(s+j*.008,k,v,d,j*.32-.47,shape)
 def sweep(s,d,v=.12):
  noise(s,d,v,120,1740,-.33,'wind');noise(s+.06,d*.9,v*.66,550,4600,.32,'wind')
  t=grid(d);add(s,np.sin(tau*(57*t+86/d*t*t))*np.sin(pi*t/d)**2,v*.51)
 def score():
  if name=='hour':
   pulse=.375
   for j,ch in enumerate([[38,45,53,60],[34,41,53,57],[33,40,52,57],[36,43,52,59],[38,45,53,60]]):
    chord(2.25*j-.56,ch,3.3,.068)
    note(j*2.25,ch[0]-12,.14,2.43,.01,'bass')
    for h in [0,2,3,4.5]:
     note(2.25*j+pulse*h,ch[1+(int(h)%3)]+12,.042,1.92,.41*sin(h),'key')
   for i in range(30):
    u=1/6+i/3;pan=(-1)**i*.36
    noise(u,.048,.086 if i%2 else .11,2100,8800,pan)
    noise(u+.013,.067,.037,700,3700,-pan)
    note(u,93 if i%2 else 91,.063,.139,pan,'bell')
   for u,d in [(1.85,.83),(2.482,1.223),(4.673,1.713),(6.28,.771)]:sweep(u,d,.039)
   for j,u in enumerate([2.253,3.39,3.591,5.811,6.041,6.237,6.401,6.601,6.758]):
    noise(u,.14,.109,660,6500,.02);noise(u+.019,.161,.063,280,1240,-.2)
    note(u,64+(j%2)*7,.109,.29,.03,'bell')
   for u in [2.252,6.754]:kick(u,.241)
   for j,m in enumerate([74,81,88]):note(6.75+j*.179,m,.071,3.23,.23,'bell')
  elif name=='apple':
   for j,ch in enumerate([[53,60,69,72],[50,57,65,72],[46,53,62,65],[48,55,64,67],[53,60,69,72]]):
    amp=.5 if j==2 else 1
    chord(2*j-.38,ch,2.78,.043*amp)
    for h in [0,1]:
     note(2*j+h,ch[h]-12,.122*amp,1.16,.02,'bass')
     chord(2*j+h+.236,ch[1:],.68,.047*amp,'pluck')
   for j,(u,m) in enumerate([(.05,77),(.326,79),(.583,81),(1.09,84),(1.479,81),(2.178,79),(2.437,77),(3.288,72),(3.531,69),(3.792,65),(4.126,62),(4.443,60),(5.8,72),(5.894,76),(5.983,79),(6.152,84),(6.646,81),(7.42,77),(7.716,79),(8.25,81),(8.633,84),(8.966,89),(9.43,84)]):
    note(u,m,.071 if j<12 else .09,1.1,.19*sin(.87*j),'bell' if j>=12 else 'key')
   for j in range(5):
    noise(j*2-1,4.1,.021,280,2200,.49*(-1)**j,'wind')
   for j in range(6):
    t=grid(.164);b=2070+17*j
    add(.209+j*.148,np.sin(tau*(b*t+(440 if j%2 else -390)*t*t/.164))*np.sin(pi*t/.164)**2,.016,.53)
   # Brittle peel, a short damp crunch, then progressively muffled bites.
   for u,a,p in [(1.917,.76,-.23),(2.585,1,-.18),(3.001,.67,-.13),(3.662,.43,-.086),(4.098,.36,.01),(4.599,.29,.091),(5.204,.42,.12),(5.625,.61,.18),(5.792,1,.27)]:
    noise(u,.067,.139*a,1710,10500*a,p)
    noise(u+.018,.191,.115*a,219,2104*a,p)
    note(u+.005,47,.113*a,.258,p,'pluck')
    for j in range(22):
     dt=j*.005+float(rng.uniform(0,.005))
     noise(u+dt,.028,.117*a*(1-dt*6.4),480,9188*a,p+float(rng.uniform(-.18,.18)))
    t=grid(.146)
    add(u+.045,np.sin(tau*(628*t-1207*t*t))*np.sin(pi*t/.146)**2,.053*a,p)
   for j,u in enumerate([5.196,5.603,5.792,6.122,9.399]):
    t=grid(.217)
    add(u,np.sin(tau*((190+37*j)*t+(593 if j>=2 else -266)*t*t))*np.exp(-16*t)*(1-np.exp(-370*t)),.172,.26)
   for j in range(19):
    u=5.89+rng.uniform(0,.563)
    noise(u,.061,.054,1601,9110,rng.uniform(-.52,.53))
   note(9.4,96,.053,.51,.235,'bell')
  elif name=='rush':
   beat=.4
   for j,ch in enumerate([[38,45,53,60],[34,41,53,57],[36,43,52,55],[38,45,53,60],[41,48,55,60],[36,43,52,59],[38,45,53,60]]):
    u=j*beat*4
    chord(u-.127,ch,2.104,.069);kit(u,beat,.91)
    for k in range(8):
     a=u+beat*k/2;note(a,ch[0]-12+12*(k%3==2),.169,.424,.02,'bass')
     m=ch[[1,2,3,2,1,3,2,3][k]]+12
     note(a,m,.056,.672,sin(k)*.49,'pluck')
    if j>=3:
     for i in range(3):note(u+i*.42,ch[3]+12+[0,3,7][i],.057,1.61,.18)
   # Continuous oscillator phase, pitch dips at gear shifts and a brighter exit.
   t=grid(dur);f=48+22*t+16*np.sin(.8*t)
   for u in [1.55,3.19,5.57,7.913]:f-=32/(1+np.exp(np.clip((u-t)*49,-60,60)))
   a=tau*np.cumsum(f)/rate
   v=np.tanh(.53*np.sin(a*2)+.61*np.sin(3*a+.11)+.227*np.sin(5*a)+.091*np.sin(8*a))
   add(0,v*(.064+.027*np.sin(3.91*t)),1,-.09)
   for i in range(26):noise(i*.399-.25,.51,.031,352,2906,(-1)**i*.57,'wind')
   for u,d in [(1.021,.647),(3.028,.421),(4.917,1.273),(7.627,.791)]:sweep(u,d,.099)
   kick(5.591,.243);noise(5.58,1.63,.076,2400,9200,.23)
  elif name=='koi':
   for j,ch in enumerate([[38,45,57,64],[34,41,53,60],[36,43,55,62],[38,45,57,64]]):
    chord(j*2.46-.97,ch,4.21,.055)
    for h in range(3):note(j*2.46+.353*h,ch[1+h],.086,2.12,-.41+.229*h,'pluck')
   for i,(u,m) in enumerate([(.24,81),(.883,79),(1.267,76),(2.058,72),(2.79,74),(3.691,69),(4.235,72),(5.086,74),(5.62,76),(6.433,81),(6.589,84),(6.813,88),(7.66,84),(8.114,79),(8.829,81)]):
    note(u,m,.071,2.51,sin(i)*.38,'bell' if i in (1,9,10,11,14) else 'key')
   for i in range(5):noise(2*i-1.27,4.538,.031,490,3780,(-1)**i*.39,'wind')
   for j,u in enumerate([.252,1.94,3.709,5.347,6.427,7.871]):
    pan=.42*cos(u*.556+.793+j*pi)
    noise(u-.182,.642,.047,400,3302,pan,'wind')
    for i in range(9 if j==4 else 4):
     t=grid(.151);a=rng.uniform(400,1712)
     bub=np.sin(tau*(t*a+t*t*4094))*np.sin(pi*t/.151)**2*np.exp(-23*t)
     add(u+rng.uniform(0,.29),bub,.126 if j==4 else .051,pan)
   noise(6.433,.67,.071,1320,8460,-.29)
  elif name=='tide':
   for j,ch in enumerate([[33,40,52,59],[29,36,52,57],[31,38,50,59],[33,40,52,59]]):
    chord(-.95+j*2.42,ch,4.3,.098);note(-.3+j*2.41,ch[0]-12,.11,3.27,0,'pad')
   for j,m in enumerate([76,71,69,64,64,69,71,76]):note(1.15+j*.967,m,.077,3.1,sin(j)*.51,'bell')
   sweep(2.12,3.07,.053)
   for i in range(6):noise(i*1.61-1.5,4,.095,20,121,.53*(-1)**i,'wind')
   for i in (1,4.4,7.7):noise(i,2.87,.035,310,5170,.5,'wind')
  elif name=='glow':
   for j,ch in enumerate([[50,57,66,69],[47,54,62,66],[43,50,59,62],[45,52,61,66],[50,57,62,66]]):
    chord(j*2-.55,ch,2.86,.043);note(j*2,ch[0],.109,1.69,0,'pluck')
    for i,m in enumerate(ch[1:]):note(j*2+.42+.38*i,m,.067,1.5,-.31,'key')
   for t,m in [(0.19,78),(.69,81),(1.48,83),(1.86,81),(2.77,78),(3.32,76),(4.24,93),(4.41,88),(5.36,74),(5.67,76),(5.94,78),(6.6,81),(7.76,85),(8.09,86),(8.58,81),(8.93,78)]:
    note(t,m,.082 if m<90 else .037,1.79,.24,'bell')
   for i in range(27):
    start=rng.uniform(-.2,10);t=grid(.142);a=tau*(rng.uniform(3550,5200)*t+920*t*t)
    add(start,np.sin(a)*np.sin(pi*t/.142)**2,.008,rng.uniform(-.85,.85))
   for j in range(3):noise(j*3.5-2,5,.018,230,1400,.55*(-1)**j,'wind')
   t=grid(1.55);add(3.29,.029*np.sin(2*pi*(203*t+12*np.sin(8*t)*.15))*np.sin(pi*t/1.55)**2,.63,.49)
   t=grid(.22);add(4.23,np.sin(tau*(760*t-1012*t*t))*np.exp(-17*t),.092)
   noise(4.47,.32,.045,610,5900,-.2)
  elif name=='train':
   for j,ch in enumerate([[48,55,64,71],[45,52,60,67],[41,48,60,64],[43,50,59,62],[48,55,64,67]]):
    chord(j*2-.22,ch,2.54,.059)
    for i in [0,1,2,3]:
     note(j*2+i*.5,ch[0]-12 if not i%2 else ch[1]-12,.131,.92,.04,'bass')
     chord(j*2+i*.5+.232,[ch[1]+12,ch[2],ch[3]],.53,.041,'pluck')
    noise(j*2-.5,2.45,.033,95,554,.32,'wind')
   for j,m in enumerate([76,79,83,81,79,76,72,71,72,76,77,79,74,71,72,76,79]):
    note(.24+.5*j,m,.089,1.12,.17,'key')
   for j in range(20):
    noise(j*.5,.138,.061,500,5100,-.26);noise(j*.5+.126,.128,.041,360,3300,.03);kick(j*.5,.079)
   for i in [1.15,1.47]:
    note(i,83,.062,1.3,.15,'bell');note(i+.005,76,.046,1.49,-.18,'bell')
  else:
   ads=name in ('camera','mint');promo=name=='intro';beat=.5 if not ads else .41666666667
   progression=[[38,45,53,60],[34,41,53,57],[41,48,55,60],[36,43,52,55]]
   bars=12 if promo else (6 if ads else 5)
   for j in range(bars):
    s=j*beat*4;ch=progression[j%4 if j!=bars-1 else 0]
    chord(s-.22,ch,beat*5,.055 if not ads else .036)
    for i in [0,1.5,2,3.5]:
     note(s+i*beat,ch[0]+(12 if i==1.5 else 0),.163 if not ads else .19,beat*1.5,0,'bass')
    for i in range(8):
     m=ch[[1,2,3,2,1,3,2,3][i]]+(12 if not ads else 0)
     if (ads and i%3==0) or not ads:note(s+beat*i/2,m,.082 if ads else .058,beat*2.2,.57*sin(i),'pluck')
    if ads or promo:kit(s,beat,.88 if j<bars-1 else .45)
    else:
     for i in range(4):kick(s+i*beat,.16)
     for i in [1,3,5,7]:noise(s+i*beat/2,.184,.034,5500,9800,.23)
    if promo:
     for i,k in enumerate([ch[3]+19,ch[3]+12,ch[2]+12]):note(s+i*.353+.04,k,.066,1.7,.26)
   if ads:
    sweep(1.92,.78,.082);sweep(5.57,1.12,.082)
    for t in [0,.12,2.41,2.52,3,3.12,5.61,6.36,6.6,6.75,8.72,8.806]:
     noise(t,.068,.115,440,10600,-.15);note(t,49,.109,.175,0,'pluck')
   if promo:
    sweep(.87,1.35,.054)
    for u in [3.333,4.83]:
     noise(u,.09,.144,1500,10500)
     noise(u+.019,.134,.113,380,2500)
     for j in range(7):noise(u+.012*j,.038,.093,1734,7331,.3*sin(j))
    for i in range(9):
     u=6.032+i/3
     noise(u,.061,.079,2400,9350,.27*(-1)**i)
     note(u+.012,90 if i%2 else 88,.044,.193,.1,'bell')
    note(13.91,81,.067,1.57,-.21,'bell')
    noise(13.62,.673,.038,620,6100,-.21,'wind')
    for j in [2.67,5.67,8.67,11.67,14.67,17.67,20.67]:sweep(j,.56,.063)
    for j in [2.97,8.97,10.21,17.97,20.97]:snap(j,.099)
    for j,m in enumerate([74,78,81,86]):note(21+j*.19,m,.094,1.85,.14,'bell')
 score()
 # Stereo early reflections and a short diffuse tail.
 for ms,g in [(38,.09),(63,.093),(116,.081),(217,.082),(329,.048),(441,.038)]:
  k=int(ms*rate/1000);y[k:]+=g*y[:-k,::-1]
 a=grid(dur);y*=np.minimum(1,a*44)[:,None]*np.minimum(1,(dur-a)*1.24)[:,None]
 y=np.tanh(y*1.1);y*=.86/(np.max(np.abs(y))+.00001)
 print(name,'RMS',round(20*np.log10(np.mean(y*y)**.5),1))
 with wave.open(str(path),'wb') as f:
  f.setnchannels(2);f.setsampwidth(2);f.setframerate(rate);f.writeframes((y*32767).astype('<i2').tobytes())
if __name__=='__main__':mix(sys.argv[1],Path(sys.argv[2]))
