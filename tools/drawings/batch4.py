from fig import *
out={}
GRAY="#6f7a86"; DARK="#2c333c"
def P(body,n,H,floor=True,br=14,y0=0): return panel(160,H-y0,body,n,(H-10) if floor else None,y0,br)
def plate(c,r=16): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{KB}" fill-opacity=".18" stroke="{KB}" stroke-width="3.5"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="3.5" fill="{KB}"/>'
def db(c): return (f'<rect x="{c[0]-5:.1f}" y="{c[1]-11:.1f}" width="10" height="22" rx="3" fill="{BG}"/>'
                   f'<rect x="{c[0]-5:.1f}" y="{c[1]-11:.1f}" width="10" height="7" rx="2" fill="{KB}"/><rect x="{c[0]-5:.1f}" y="{c[1]+4:.1f}" width="10" height="7" rx="2" fill="{KB}"/>'
                   f'<line x1="{c[0]:.1f}" y1="{c[1]-4:.1f}" x2="{c[0]:.1f}" y2="{c[1]+4:.1f}" stroke="{KB}" stroke-width="3"/>')
STAND=(('ang',90,90,0),('ang',91,90,0))
H=200
def shoulder(hip,ang): return (hip[0]+44*math.cos(math.radians(ang)), hip[1]+44*math.sin(math.radians(ang)))

# ---- Back squat (bar on the upper back)
BK=('pts',(-12,16),(-6,-1))
h1=(76,121); s1,_=figure(h1,-90,BK,BK,*STAND); s1=s1+plate((shoulder(h1,-90)[0]-6,shoulder(h1,-90)[1]-2))
h2=(56,152); a2=-52; s2,_=figure(h2,a2,BK,BK,('ik',(88,186),-1,0),('ik',(84,186),-1,0),head=-60)
sh2=shoulder(h2,a2); s2+=plate((sh2[0]-5,sh2[1]-3))+arrow("M132 160 L132 110",dashed=False)
out['back-squat']=[P(s1+arrow("M128 100 L128 150"),1,H),P(s2,2,H)]

# ---- Front squat (bar on the front of the shoulders, elbows high)
FRk=('pts',(20,6),(8,-3))
f1,_=figure((74,121),-90,FRk,FRk,*STAND); f1+=plate((84,75))+arrow("M128 100 L128 150")
f2,_=figure((60,156),-76,FRk,FRk,('ik',(88,186),-1,0),('ik',(84,186),-1,0),head=-82)
sf=shoulder((60,156),-76); f2+=plate((sf[0]+10,sf[1]-2))+arrow("M132 160 L132 110",dashed=False)
out['front-squat']=[P(f1,1,H),P(f2,2,H)]

# ---- Deadlift (bar from the floor)
d1,_=figure((56,147),-35,('ik',(88,174),-1),('ik',(87,174),-1),('ik',(80,186),-1,0),('ik',(76,186),-1,0),head=-25)
d1+=plate((88,174))+arrow("M128 160 L128 110",dashed=False)
d2,pd=figure((76,121),-90,('ang',87,87),('ang',88,88),*STAND)
d2+=plate(pd['aN'][2])+arrow("M50 121 L68 121",dashed=False)
out['deadlift']=[P(d1,1,H),P(d2,2,H)]

# ---- Romanian deadlift
r1,pr=figure((76,122),-88,('ang',87,87),('ang',88,88),('ik',(78,186),-1,0),('ik',(74,186),-1,0))
r1+=plate(pr['aN'][2])
r2,_=figure((60,128),-15,('ik',(100,167),-1),('ik',(99,167),-1),('ik',(86,186),-1,0),('ik',(82,186),-1,0),head=-8)
r2+=plate((100,167))+arrow("M40 110 L20 114")
out['rdl']=[P(r1+arrow("M118 120 L118 160"),1,H),P(r2,2,H)]

# ---- Lunge (forward)
l1,_=figure((76,121),-90,('ang',92,90),('ang',94,90),*STAND)
l2,_=figure((70,154),-90,('ang',92,90),('ang',94,90),('ang',0,90,0),('ik',(40,181),-1,40))
out['lunge']=[P(l1+arrow("M96 182 L132 182",dashed=False),1,H),P(l2+arrow("M36 130 L36 160"),2,H)]

# ---- Bulgarian split squat (rear foot on a bench, dumbbells)
bench=f'<rect x="4" y="150" width="38" height="12" rx="3" fill="{GRAY}"/><line x1="12" y1="162" x2="12" y2="190" stroke="{GRAY}" stroke-width="5"/><line x1="34" y1="162" x2="34" y2="190" stroke="{GRAY}" stroke-width="5"/>'
b1,p=figure((82,124),-90,('ang',92,90),('ang',94,90),('ik',(88,186),-1,0),('ik',(34,147),-1,180),bells=[])
b1+=db(p['aN'][2])
b2,p=figure((76,152),-86,('ang',92,90),('ang',94,90),('ik',(102,186),-1,0),('ik',(34,147),-1,180))
b2+=db(p['aN'][2])+arrow("M136 130 L136 160")
out['bulgarian']=[P(bench+b1,1,H),P(bench+b2,2,H)]

# ---- Hip thrust (upper back on a bench, bar on the hips)
bench2=f'<rect x="2" y="140" width="40" height="12" rx="3" fill="{GRAY}"/><line x1="10" y1="152" x2="10" y2="190" stroke="{GRAY}" stroke-width="5"/><line x1="34" y1="152" x2="34" y2="190" stroke="{GRAY}" stroke-width="5"/>'
def ht(hip):
    sh=(42,134); tang=math.degrees(math.atan2(sh[1]-hip[1],sh[0]-hip[0]))
    rel=(hip[0]-sh[0]-2,hip[1]-sh[1]-12); arm=('pts',(rel[0]*0.45,rel[1]*0.45-10),rel)
    b,_=figure(hip,tang,arm,arm,('ik',(116,186),-1,0),('ik',(112,186),-1,0),head=tang+180+10 if False else 186)
    return b+plate((hip[0],hip[1]-14))
out['hip-thrust']=[P(bench2+ht((80,176)),1,H,y0=84),P(bench2+ht((86,134))+arrow("M140 170 L140 130",dashed=False),2,H,y0=84)]

# ---- Leg press (45° sled)
H=160
def lp(ext):
    hip=(58,128); tang=-148
    d=62 if ext else 40
    ank=(hip[0]+d*math.cos(math.radians(-40)), hip[1]+d*math.sin(math.radians(-40)))
    ux,uy=math.cos(math.radians(50)),math.sin(math.radians(50))
    plat=f'<line x1="{ank[0]-14*ux:.1f}" y1="{ank[1]-14*uy+4:.1f}" x2="{ank[0]+14*ux:.1f}" y2="{ank[1]+14*uy+4:.1f}" stroke="{GRAY}" stroke-width="6"/>'
    rail=f'<line x1="{ank[0]+6:.1f}" y1="{ank[1]+12:.1f}" x2="150" y2="{ank[1]+12-(150-ank[0]-6)*0.84:.1f}" stroke="{GRAY}" stroke-width="3" opacity=".6"/>'
    seat=(f'<line x1="8" y1="96" x2="52" y2="134" stroke="{GRAY}" stroke-width="7"/><line x1="52" y1="134" x2="78" y2="134" stroke="{GRAY}" stroke-width="7"/>'
          f'<line x1="40" y1="138" x2="40" y2="150" stroke="{GRAY}" stroke-width="5"/><line x1="10" y1="150" x2="150" y2="150" stroke="{GRAY}" stroke-width="4"/>')
    b,_=figure(hip,tang,('ik',(72,138),1),('ik',(70,138),1),('ik',ank,-1,-40),('ik',(ank[0]-2,ank[1]+2),-1,-40),head=-150)
    return '<g transform="translate(14,0)">'+seat+rail+plat+b+'</g>'
out['leg-press']=[P(lp(True),1,H,False),P(lp(False)+arrow("M150 40 L128 62"),2,H,False)]

# ---- Calf raise (balls of the feet on a step)
H=200
step=f'<rect x="96" y="166" width="54" height="24" rx="3" fill="{DARK}" stroke="{GRAY}" stroke-width="3"/>'
def calf(up):
    toe=(104,164)
    fa=50 if up else -28
    ank=(toe[0]-10*math.cos(math.radians(fa)), toe[1]-10*math.sin(math.radians(fa)))
    hip=(ank[0],ank[1]-65)
    b,_=figure(hip,-90,('ang',92,90),('ang',94,90),('ang',90,90,fa),('ang',91,89,fa))
    return b
out['calf-raise']=[P(step+calf(False),1,H),P(step+calf(True)+arrow("M50 150 L50 110",dashed=False),2,H)]

open('batch4_out.py','w').write('OUT='+repr(out))
print({k:len(v) for k,v in out.items()})
