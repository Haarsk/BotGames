# Bande son du « Phare qui comptait les vagues » : son (P33) et musique (P40) synthétisés, aucune voix.
import numpy as np, wave
SR=48000; END=186.0; N=int(SR*END)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
S={'s1':(11,29),'s2':(33,48),'s3':(48,59),'s4':(63,83),'s5':(83,105),'s6':(105,130),'s7':(130,162)}
CARDS=[(0,5),(5,11),(29,33),(59,63),(162,168)]
def add(sig,t0,pan=0.0,g=1.0):
    i=int(t0*SR)
    if i>=N: return
    s=sig[:max(0,N-i)]*g
    if i<0: s=s[-i:]; i=0
    L[i:i+len(s)]+=s*np.sqrt(0.5*(1-pan)); R[i:i+len(s)]+=s*np.sqrt(0.5*(1+pan))
def colored(n,lo,hi):  # bruit filtré par bande (domaine fréquentiel)
    x=rng.standard_normal(n); F=np.fft.rfft(x); f=np.fft.rfftfreq(n,1/SR)
    m=((f>=lo)&(f<=hi)).astype(float); m*=1/np.maximum(f,20)**0.5
    y=np.fft.irfft(F*m,n); return y/np.max(np.abs(y))
def env(n,a,d):
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/d); return e
f2h=lambda m:440*2**((m-69)/12)
tt=np.arange(N)/SR

# --- ressac continu : houle de 4 s (P15/P33), plus calme sur les cartons ---
surf=colored(N,80,2500)*0.5+colored(N,200,6000)*0.15
sw=0.55+0.45*np.sin(2*np.pi*tt/4.0)**2
gate=np.ones(N)
for a,b in CARDS:
    m=(tt>=a)&(tt<b); gate[m]=0.25
gate[tt>=168]=0.15
k=int(0.5*SR); gate=np.convolve(gate,np.ones(k)/k,'same')
surfR=np.roll(surf,int(0.13*SR))
L+=surf*sw*gate*0.16; R+=surfR*sw*gate*0.16
# vent : souffle filtré stéréo
wind=colored(N,300,1400); wl=0.4+0.6*np.sin(2*np.pi*tt/11)**2
L+=wind*wl*gate*0.05; R+=np.roll(wind,SR//3)*wl*gate*0.05

# --- « tic » boisé à chaque vague comptée (scène 2) ---
def tic():
    n=int(0.09*SR); t=np.arange(n)/SR
    return (np.sin(2*np.pi*950*t)*0.7+np.sin(2*np.pi*1900*t)*0.25+rng.standard_normal(n)*0.15)*np.exp(-t/0.018)
k=0
while True:
    t0=S['s2'][0]+k*0.36
    if t0>=S['s2'][1]-0.2: break
    if k>=1: add(tic(),t0,pan=0.3*np.sin(k),g=0.22 if k<37 else 0.14)
    k+=1

# --- bourdonnement chaud de la lanterne qui s'allume ---
def hum(dur,lvl):
    n=int(dur*SR); t=np.arange(n)/SR
    s=np.sin(2*np.pi*73.4*t)+0.4*np.sin(2*np.pi*146.8*t)+0.15*np.sin(2*np.pi*220.2*t)
    e=np.minimum(1,t/1.5)*np.minimum(1,(dur-t)/1.5); return s*e*lvl
add(hum(18,0.05),11); add(hum(4,0.12),53.0); add(hum(25,0.07),105); add(hum(32,0.09),130)

# --- cri d'Ardoise : courte note de flûte qui monte ---
def flute(m0,m1,dur,vib=5.0):
    n=int(dur*SR); t=np.arange(n)/SR
    f=f2h(m0)+(f2h(m1)-f2h(m0))*np.minimum(1,t/(dur*0.6))
    ph=2*np.pi*np.cumsum(f*(1+0.006*np.sin(2*np.pi*vib*t)))/SR
    s=np.sin(ph)+0.18*np.sin(2*ph)+0.06*np.sin(3*ph)+rng.standard_normal(n)*0.02
    a=min(0.06,dur/4); e=np.minimum(1,t/a)*np.minimum(1,(dur-t)/max(0.08,dur*0.3)); return s*e
for t0 in [50.5,53.4,66,72,79,88,96,101,127.5]: add(flute(81,86,0.35),t0,pan=-0.2,g=0.10)

# --- étoiles qui tintent comme du cristal (scène 6) ---
def bell(m,dur=3.0):
    n=int(dur*SR); t=np.arange(n)/SR; f=f2h(m)
    s=sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t/(dur*d)) for r,a,d in [(1,1,.5),(2.76,.5,.25),(5.4,.3,.12),(8.9,.15,.06)])
    return s*np.minimum(1,t/0.003)
PENTA=[86,88,90,93,95,98,100,102,105,107]
for i in range(10): add(bell(PENTA[i],2.5),105+i*1.15+1,pan=-0.6+i*0.13,g=0.05)
for i in range(5): add(bell([93,97,100,102,105][i],2.5),105+13+i*1.15+1,pan=0.5,g=0.05)

# --- corne du cargo qui répond au phare sur deux notes douces ---
def horn(m,dur):
    n=int(dur*SR); t=np.arange(n)/SR; f=f2h(m); ph=2*np.pi*f*t
    s=sum(np.sin(k*ph)/k**1.3 for k in range(1,9)); e=np.minimum(1,t/0.4)*np.minimum(1,(dur-t)/0.8); return s*e
add(hum(3,0.14),146.5)                         # le phare
add(horn(45,1.6),149.0,pan=0.5,g=0.05); add(horn(38,2.4),150.8,pan=0.5,g=0.05)   # la corne : la, ré

# --- musique (P40) : ré mineur → ré majeur à l'aube, harpe (houle de 4 notes), flûte d'Ardoise, cordes, carillon ---
def harp(m,dur=2.4):
    f=f2h(m); n=int(dur*SR); P=int(SR/f)
    buf=rng.uniform(-1,1,P); out=np.zeros(n)
    for i in range(0,n,P):   # Karplus-Strong par blocs
        out[i:i+P]=buf[:min(P,n-i)]; buf=0.5*(buf+np.roll(buf,1))*0.996
    return out*np.minimum(1,np.arange(n)/SR/0.002)
def pad(ms,dur):
    n=int(dur*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for m in ms:
        for dt in (-0.12,0.0,0.12):
            f=f2h(m+dt); ph=2*np.pi*f*t; s+=np.sin(ph)+0.3*np.sin(2*ph)+0.12*np.sin(3*ph)
    e=np.minimum(1,t/1.8)*np.minimum(1,(dur-t)/1.8); return s*e/len(ms)/3
MIN=[[50,57,62,65],[46,53,58,62],[41,48,53,57],[48,55,60,64]]   # Ré m – Si♭ – Fa – Do
MAJ=[[50,57,62,66],[43,50,55,59],[50,57,62,66],[45,52,57,61]]   # Ré – Sol – Ré – La
def chordAt(t):
    prog=MAJ if t>=150 else MIN; return prog[int(t//8)%4]
# harpe : motif de 4 notes par houle de 4 s, de la première scène au générique
t=11.0
while t<END-2:
    inc=any(a<=t<b for a,b in CARDS[2:])
    if not inc:
        ch=chordAt(t); mot=[ch[0]+12,ch[1]+12,ch[2]+12,ch[1]+12]
        for j,m in enumerate(mot): add(harp(m),t+j*1.0,pan=-0.3+0.2*j,g=0.17 if t<150 else 0.2)
    t+=4.0
# cordes douces pour les étoiles et le final
for t0 in range(104,168,8): add(pad(chordAt(t0)[1:],8.6),t0-0.3,g=0.06)
for t0 in range(168,184,8): add(pad(chordAt(t0)[1:],8.6),t0-0.3,g=0.05)
# thème d'Ardoise (flûte), puis réunion des deux thèmes au final
THEME=[(74,1),(77,1),(81,2),(79,1),(77,1),(76,2)]
def theme(t0,tr=0,g=0.09):
    t=t0
    for m,d in THEME: add(flute(m+tr,m+tr,d*0.95,5.5),t,pan=-0.15,g=g); t+=d
theme(64); theme(84); theme(92,tr=2)
MAJTHEME=[(74,1),(78,1),(81,2),(79,1),(78,1),(74,2)]
t=152
for m,d in MAJTHEME+MAJTHEME:
    add(flute(m,m,d*0.95,5.5),t,pan=-0.15,g=0.09); t+=d
# carillon final
for i,m in enumerate([86,90,93,98,93,90,86]): add(bell(m,3.5),158+i*0.5,pan=0.3,g=0.06)
# titre et cartons : une note de harpe isolée
add(harp(62,3),5.2,g=0.2); add(harp(69,3),5.7,g=0.15)

# --- silence total au moment où la lumière guide le cargo (P33 de Gnomon non retenu : on garde le ressac) ---
# mixage
mx=max(np.max(np.abs(L)),np.max(np.abs(R)))
L/=mx/0.89; R/=mx/0.89
fo=np.minimum(1,(END-tt)/2.0); L*=fo; R*=fo
st=(np.stack([L,R],1)*32767).astype(np.int16)
w=wave.open('/tmp/film/render/son.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
print('ok',END)
