from fig import *
import front as FRN
out={}
GRAY="#6f7a86"; DARK="#2c333c"
def P(body,n,H,floor=True,br=14,y0=0): return panel(160,H-y0,body,n,(H-10) if floor else None,y0,br)
def plate(c,r=16): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{KB}" fill-opacity=".18" stroke="{KB}" stroke-width="3.5"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="3.5" fill="{KB}"/>'
def dbv(c): return (f'<rect x="{c[0]-5:.1f}" y="{c[1]-11:.1f}" width="10" height="22" rx="3" fill="{BG}"/>'
                    f'<rect x="{c[0]-5:.1f}" y="{c[1]-11:.1f}" width="10" height="7" rx="2" fill="{KB}"/><rect x="{c[0]-5:.1f}" y="{c[1]+4:.1f}" width="10" height="7" rx="2" fill="{KB}"/>'
                    f'<line x1="{c[0]:.1f}" y1="{c[1]-4:.1f}" x2="{c[0]:.1f}" y2="{c[1]+4:.1f}" stroke="{KB}" stroke-width="3"/>')
def dbh(c): return (f'<rect x="{c[0]-11:.1f}" y="{c[1]-5:.1f}" width="22" height="10" rx="3" fill="{BG}"/>'
                    f'<rect x="{c[0]-11:.1f}" y="{c[1]-5:.1f}" width="7" height="10" rx="2" fill="{KB}"/><rect x="{c[0]+4:.1f}" y="{c[1]-5:.1f}" width="7" height="10" rx="2" fill="{KB}"/>'
                    f'<line x1="{c[0]-4:.1f}" y1="{c[1]:.1f}" x2="{c[0]+4:.1f}" y2="{c[1]:.1f}" stroke="{KB}" stroke-width="3"/>')
STAND=(('ang',90,90,0),('ang',91,90,0))
H=200

# ---- Bench press (flat bench, barbell)
bench=(f'<rect x="26" y="146" width="88" height="9" rx="3" fill="{GRAY}"/>'
       f'<line x1="40" y1="155" x2="40" y2="190" stroke="{GRAY}" stroke-width="5"/><line x1="100" y1="155" x2="100" y2="190" stroke="{GRAY}" stroke-width="5"/>')
def bp(up):
    hip=(100,139)
    arm=('ang',-88,-90) if up else ('pts',(-6,16),(8,-11))
    b,p=figure(hip,180,arm,arm,('ik',(132,186),-1,0),('ik',(128,186),-1,0),head=182)
    return b+plate(p['aN'][2])
out['bench']=[P(bench+bp(True)+arrow("M110 60 L110 110"),1,H,y0=30),P(bench+bp(False)+arrow("M110 110 L110 60",dashed=False),2,H,y0=30)]

# ---- Incline dumbbell press
inc=(f'<line x1="22" y1="112" x2="70" y2="152" stroke="{GRAY}" stroke-width="8"/><line x1="70" y1="156" x2="100" y2="156" stroke="{GRAY}" stroke-width="7"/>'
     f'<line x1="62" y1="160" x2="62" y2="190" stroke="{GRAY}" stroke-width="5"/>')
def idb(up):
    hip=(84,148)
    arm=('ang',-84,-88) if up else ('pts',(10,20),(12,-2))
    b,p=figure(hip,-140,arm,arm,('ik',(118,186),-1,0),('ik',(114,186),-1,0),head=-130)
    return b+dbh(p['aN'][2])
out['incline-db']=[P(inc+idb(True)+arrow("M110 40 L110 80"),1,H,y0=20),P(inc+idb(False)+arrow("M110 80 L110 40",dashed=False),2,H,y0=20)]

# ---- Overhead press (barbell)
RK=('pts',(9,19),(11,-2))
o1,p=figure((76,121),-90,RK,RK,*STAND); o1+=plate((p['aN'][2][0]+2,p['aN'][2][1]-2))+arrow("M128 100 L128 50",dashed=False)
o2,p=figure((76,121),-90,('ang',-92,-90),('ang',-91,-90),*STAND,head=-90,headtop=True); o2+=plate(p['aN'][2])
out['ohp']=[P(o1,1,H),P(o2,2,H)]

# ---- Push-up
def pu(top):
    toes=(16,186)
    sh=(122,136) if top else (118,166)
    a=math.degrees(math.atan2(toes[1]-sh[1],toes[0]-sh[0]))
    hip=(sh[0]+44*math.cos(math.radians(a)), sh[1]+44*math.sin(math.radians(a)))
    arm=('ang',90,90) if top else ('pts',(-12,-6),(4,21))
    b,_=figure(hip,a+180,arm,arm,('ang',a,a,80),('ang',a+1,a,80),head=a+180+8)
    return b
out['pushup']=[P(pu(True),1,H,y0=90),P(pu(False)+arrow("M146 104 L146 128"),2,H,y0=90)]

# ---- Dip (parallel bars)
bars=f'<line x1="40" y1="102" x2="150" y2="102" stroke="{GRAY}" stroke-width="2" opacity=".5"/><circle cx="96" cy="102" r="5" fill="{GRAY}"/>'
dp1,_=figure((80,95),-86,('ik',(96,100),1),('ik',(97,100),1),('ang',96,140,100),('ang',94,138,100),headtop=True)
dp2,_=figure((100,113),-60,('pts',(-26,0),(-26,25)),('pts',(-25,1),(-25,25)),('ang',112,150,100),('ang',110,148,100),head=-62,headtop=True)
out['dip']=[P(bars+dp1,1,H,False),P(bars+dp2+arrow("M146 30 L146 60"),2,H,False)]

# ---- Triceps pushdown (cable)
tower=f'<rect x="138" y="6" width="14" height="184" rx="3" fill="{DARK}" stroke="{GRAY}" stroke-width="3"/><circle cx="138" cy="24" r="4" fill="{GRAY}"/>'
def pd(down):
    arm=('ang',94,84) if down else ('ang',96,-4)
    b,p=figure((90,121),-88,arm,arm,*STAND)
    h=p['aN'][2]
    return tower+f'<line x1="138" y1="24" x2="{h[0]:.1f}" y2="{h[1]:.1f}" stroke="{GRAY}" stroke-width="2"/>'+b+f'<line x1="{h[0]:.1f}" y1="{h[1]-5:.1f}" x2="{h[0]:.1f}" y2="{h[1]+7:.1f}" stroke="{KB}" stroke-width="5"/>'
out['pushdown']=[P(pd(False),1,H),P(pd(True)+arrow("M40 70 L40 110"),2,H)]

# ---- Lateral raise: only a front view makes sense
def lat(up):
    F=150; cx=80; hy=F-4-65; sy=hy-44
    if up: R=((cx-38,sy+2),(cx-62,sy+4)); Lf=((cx+38,sy+2),(cx+62,sy+4))
    else: R=((cx-20,sy+24),(cx-21,sy+49)); Lf=((cx+20,sy+24),(cx+21,sy+49))
    body,_=FRN.front(cx,F,sy=sy,hy=hy,armR=R,armL=Lf)
    return body+dbv(R[1])+dbv(Lf[1])
out['lateral-raise']=[panel(160,160,lat(False),1,150,0,14),panel(160,160,lat(True)+arrow("M30 76 Q 22 60 30 46")+arrow("M130 76 Q 138 60 130 46"),2,150,0,14)]

open('batch5_out.py','w').write('OUT='+repr(out))
print({k:len(v) for k,v in out.items()})
