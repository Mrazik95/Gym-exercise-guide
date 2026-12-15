from fig import *
out={}
GRAY="#6f7a86"; DARK="#2c333c"
def grip(c): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="6" fill="{BG}"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="4.5" fill="{KB}"/>'
STAND=(('ang',90,90,0),('ang',91,90,0))

# ---- Plank (forearms)
sh=(118,160); toes=(18,186)
a=math.degrees(math.atan2(toes[1]-sh[1],toes[0]-sh[0]))
hip=(sh[0]+44*math.cos(math.radians(a)), sh[1]+44*math.sin(math.radians(a)))
pl,_=figure(hip,a+180,('pts',(0,25),(24,25)),('pts',(1,25),(25,25)),('ang',a,a,80),('ang',a+1,a,80),head=a+180+6)
out['plank']=[panel(160,100,pl,None,190,100)]

# ---- Hanging leg raise
bar=f'<line x1="20" y1="24" x2="140" y2="24" stroke="{GRAY}" stroke-width="2" opacity=".5"/><circle cx="80" cy="24" r="5" fill="{GRAY}"/>'
h1,_=figure((80,119),-90,('ang',-90,-90),('ang',-88,-90),('ang',92,90,70),('ang',90,90,70),headtop=True)
h2,_=figure((76,118),-84,('pts',(2,-25),(4,-50)),('pts',(3,-25),(5,-50)),('ang',-12,-12,-12),('ang',-10,-12,-12),headtop=True)
h2+=f'<path d="M 120 176 A 54 54 0 0 0 150 118" fill="none" stroke="{ARROW}" stroke-width="3" stroke-dasharray="5 4" marker-end="url(#ah)"/>'
out['hanging-raise']=[panel(160,190,bar+h1,1,None,10,14),panel(160,190,bar+h2,2,None,10,14)]

# ---- Dead bug (lying on the back)
def db_(ext):
    hip=(112,176)
    up=('ang',-90,-90)
    aN=('ang',186,186) if ext else up
    leg90=('ang',-90,0,-20)
    lF=('ang',-4,-4,-20) if ext else ('ang',-88,0,-20)
    b,_=figure(hip,180,aN,up,leg90,lF,head=182)
    return b
out['dead-bug']=[panel(200,96,db_(False),1,186,96,14),panel(200,96,db_(True)+arrow("M44 160 L20 160")+arrow("M160 156 L184 168"),2,186,96,14)]

# ---- Pallof press (cable from the side: the tower is drawn faded, behind)
def pallof(out_):
    tower=(f'<rect x="10" y="40" width="10" height="150" rx="2" fill="{DARK}" stroke="{GRAY}" stroke-width="2" opacity=".55"/>'
           f'<circle cx="20" cy="76" r="3" fill="{GRAY}" opacity=".7"/>')
    arm=('ang',4,2) if out_ else ('pts',(6,22),(14,8))
    b,p=figure((78,121),-90,arm,arm,('ang',86,94,0),('ang',96,88,0))
    h=p['aN'][2]
    return tower+f'<line x1="20" y1="76" x2="{h[0]:.1f}" y2="{h[1]:.1f}" stroke="{GRAY}" stroke-width="2" stroke-dasharray="2 3"/>'+b+grip(h)
out['pallof']=[panel(160,200,pallof(False),1,190,0,14),panel(160,200,pallof(True)+arrow("M112 50 L140 50",dashed=False),2,190,0,14)]

open('batch7_out.py','w').write('OUT='+repr(out))
print({k:len(v) for k,v in out.items()})
