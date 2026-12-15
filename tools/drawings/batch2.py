from fig import *
out={}
GRAY="#6f7a86"; DARK="#2c333c"
def P(body,n,H,floor=True,br=14): return panel(160,H,body,n,(H-10) if floor else None,0,br)
def ret(txt,H,yc=None):
    yc=yc or H/2
    a=arrow(f"M118 {yc-20} A 38 38 0 1 1 46 {yc}",dashed=False)
    return panel(160,H,a+f'<text x="80" y="{yc+62}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="22" font-weight="700" fill="{ARROW}">{txt}</text>')
def ball(c,r=10): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r+2}" fill="{BG}"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{KB}"/><path d="M{c[0]-r+2:.1f} {c[1]:.1f} Q {c[0]:.1f} {c[1]-4:.1f} {c[0]+r-2:.1f} {c[1]:.1f}" fill="none" stroke="{BG}" stroke-width="1.5"/>'
def plate(c,r=16): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{KB}" fill-opacity=".18" stroke="{KB}" stroke-width="3.5"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="3.5" fill="{KB}"/>'

# ---------------- Rowing (erg) ----------------
def rpanel(body,n): 
    num=(f'<circle cx="18" cy="18" r="14" fill="#2c333c"/><text x="18" y="24" text-anchor="middle" font-family="system-ui,sans-serif" font-size="17" font-weight="700" fill="#c9d1d9">{n}</text>') if n else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 150" role="img">{DEFS}{body}{num}</svg>'
ANK=(164,114)
def rower(hip,torso,armN,handle,head=None):
    m=(f'<line x1="26" y1="127" x2="204" y2="127" stroke="{GRAY}" stroke-width="5"/>'
       f'<line x1="40" y1="127" x2="36" y2="142" stroke="{GRAY}" stroke-width="4"/><line x1="196" y1="127" x2="200" y2="142" stroke="{GRAY}" stroke-width="4"/>'
       f'<line x1="156" y1="104" x2="172" y2="127" stroke="{GRAY}" stroke-width="5"/>'
       f'<circle cx="222" cy="100" r="13" fill="none" stroke="{GRAY}" stroke-width="4"/><line x1="214" y1="110" x2="204" y2="127" stroke="{GRAY}" stroke-width="4"/>'
       f'<rect x="{hip[0]-12:.1f}" y="{hip[1]+4:.1f}" width="24" height="7" rx="2" fill="{GRAY}"/>'
       f'<line x1="{handle[0]:.1f}" y1="{handle[1]:.1f}" x2="212" y2="102" stroke="{GRAY}" stroke-width="2"/>')
    b,_=figure(hip,torso,armN,armN,('ik',ANK,-1,-62),('ik',(ANK[0]-2,ANK[1]+1),-1,-62),head=head if head is not None else torso)
    return m+b+f'<line x1="{handle[0]:.1f}" y1="{handle[1]-6:.1f}" x2="{handle[0]:.1f}" y2="{handle[1]+6:.1f}" stroke="{KB}" stroke-width="5"/>'
r1=rower((152,112),-56,('ik',(204,106),1),(205,106),head=-40)
r2=rower((104,112),-62,('ik',(152,102),1),(153,102),head=-48)+arrow("M80 92 L54 92",dashed=False)
r3=rower((100,112),-100,('pts',(-12,24),(12,30)),(112,108),head=-92)
retr=panel(240,150,arrow("M150 50 A 34 34 0 1 1 86 68",dashed=False)+f'<text x="120" y="128" text-anchor="middle" font-family="system-ui,sans-serif" font-size="22" font-weight="700" fill="{ARROW}">3 → 1</text>')
out['row-erg']=[rpanel(r1,1),rpanel(r2,2),rpanel(r3,3),retr]

# ---------------- Air bike ----------------
H=160
def bike(phase):
    hub=(98,128); fan=(134,104)
    k=1 if phase==0 else -1
    pN=(hub[0]+10*k,hub[1]-6*k); pF=(hub[0]-10*k,hub[1]+6*k)
    hipb=(70,94)
    s=(f'<circle cx="{fan[0]}" cy="{fan[1]}" r="22" fill="none" stroke="{GRAY}" stroke-width="4"/>'
       f'<path d="M{fan[0]-15} {fan[1]} L{fan[0]+15} {fan[1]} M{fan[0]} {fan[1]-15} L{fan[0]} {fan[1]+15}" stroke="{GRAY}" stroke-width="2"/>'
       f'<path d="M 66 104 L 98 128 L {fan[0]} {fan[1]} M 98 128 L 86 150 M 98 128 L 124 150 M 60 150 L 140 150" fill="none" stroke="{GRAY}" stroke-width="5"/>'
       f'<rect x="58" y="97" width="24" height="7" rx="3" fill="{GRAY}"/>')
    hN=(118-14*k,64+4*k) ; hF=(118+14*k,64-4*k)
    s+=f'<path d="M {fan[0]-6} {fan[1]-14} L {hF[0]:.1f} {hF[1]:.1f}" stroke="{GRAY}" stroke-width="4"/>'
    b,_=figure(hipb,-72,('ik',hN,1),('ik',hF,1),('ik',pN,-1,0),('ik',pF,-1,0))
    b+=f'<path d="M {fan[0]-6} {fan[1]-14} L {hN[0]:.1f} {hN[1]:.1f}" stroke="{GRAY}" stroke-width="4"/>'
    return s+b
out['air-bike']=[P(bike(0)+arrow("M110 44 L130 40",dashed=False),1,H,False),P(bike(1)+arrow("M120 44 L100 48",dashed=False),2,H,False)]

# ---------------- Burpee ----------------
F=190
D=40
sq,_=figure((62,118+D),-30,('ik',(100,187),-1),('ik',(98,187),-1),('ik',(80,186),-1,0),('ik',(76,186),-1,0),head=-20)
pl,_=figure((74,152),-25,('ik',(114,187),-1),('ik',(112,187),-1),('ang',155,155,80),('ang',156,156,80),head=-20)
pl+=arrow("M40 140 L18 152")
ch,_=figure((66,180),0,('pts',(-8,-14),(2,6)),('pts',(-9,-13),(1,6)),('ang',180,180,60),('ang',181,180,60),head=-8)
ch+=arrow("M100 140 L100 164")
jp,_=figure((80,112),-90,('ang',-98,-92),('ang',-94,-90),('ang',92,90,60),('ang',89,90,60),head=-90,headtop=True)
jp+=arrow("M124 170 L124 130",dashed=False)
out['burpee']=[panel(160,130,sq,1,190,70,14),panel(160,130,pl,2,190,70,14),P(ch,3,200),P(jp,4,200)]

# ---------------- Box jump ----------------
H=200
box=f'<rect x="98" y="138" width="54" height="52" rx="3" fill="{DARK}" stroke="{GRAY}" stroke-width="3"/>'
d1,_=figure((46,131),-66,('ang',118,118),('ang',116,116),('ik',(60,186),-1,0),('ik',(56,186),-1,0))
d1+=arrow("M54 100 C 70 60, 100 60, 116 96")
d2,_=figure((80,92),-78,('ang',4,-6),('ang',0,-8),('ang',-24,104,40),('ang',-20,106,40))
d3,_=figure((122,69),-90,('ang',92,90),('ang',94,90),('ang',90,90,0),('ang',91,90,0))
out['box-jump']=[P(box+d1,1,H),P(box+d2,2,H),P(box+d3,3,H)]

# ---------------- Wall ball ----------------
wall=(f'<line x1="150" y1="4" x2="150" y2="190" stroke="{GRAY}" stroke-width="5"/>'
      f'<line x1="132" y1="14" x2="148" y2="14" stroke="{ARROW}" stroke-width="4"/>')
w1,p=figure((60,156),-68,('ik',(96,124),1),('ik',(94,125),1),('ik',(88,186),-1,0),('ik',(84,186),-1,0),head=-75)
w1+=ball((104,116))+arrow("M126 120 L126 160")
w2,p=figure((74,121),-88,('ang',-62,-62),('ang',-60,-60),('ang',90,90,0),('ang',91,90,0),head=-80)
w2+=ball((128,24))+arrow("M110 60 L124 36",dashed=False)
out['wall-ball']=[P(wall+w1,1,H),P(wall+w2,2,H)]

# ---------------- Thruster (barbell) ----------------
FR=('pts',(20,6),(8,-3))
t1,_=figure((74,121),-90,FR,FR,('ang',90,90,0),('ang',91,90,0)); t1+=plate((84,75))
t2,_=figure((60,156),-74,FR,FR,('ik',(88,186),-1,0),('ik',(84,186),-1,0),head=-80)
t2=t2+plate((sh2:=(60+44*math.cos(math.radians(-74)),156+44*math.sin(math.radians(-74))))[0]+10 if False else (60+12.1+10,156-42.3+-2))
t2+=arrow("M130 110 L130 160")
t3,_=figure((74,121),-90,('ang',-93,-90),('ang',-91,-90),('ang',90,90,0),('ang',91,90,0),head=-94,headtop=True)
t3+=plate((72,26))+arrow("M128 170 L128 110",dashed=False)
out['thruster']=[P(t1,1,H),P(t2,2,H),P(t3,3,H)]

# ---------------- Double-under ----------------
H=180
du,_=figure((80,98),-90,('ang',100,20),('ang',98,22),('ang',92,90,62),('ang',89,90,62))
rope=f'<ellipse cx="86" cy="94" rx="28" ry="74" fill="none" stroke="{KB}" stroke-width="3"/>'
spin=(f'<path d="M 128 40 A 50 60 0 0 1 128 150" fill="none" stroke="{ARROW}" stroke-width="3" marker-end="url(#ah)"/>'
      f'<text x="150" y="104" text-anchor="end" font-family="system-ui,sans-serif" font-size="20" font-weight="700" fill="{ARROW}">2×</text>')
out['double-under']=[P(rope+du+spin,None,H)]

# ---------------- Pull-up ----------------
H=200
bar=f'<line x1="20" y1="24" x2="140" y2="24" stroke="{GRAY}" stroke-width="2" opacity=".5"/><circle cx="80" cy="24" r="5" fill="{GRAY}"/>'
hang,_=figure((80,120),-90,('ang',-90,-90),('ang',-88,-90),('ang',98,80,70),('ang',96,82,70),headtop=True)
top,_=figure((76,70),-86,('pts',(17,15),(3,-2)),('pts',(18,14),(4,-2)),('ang',96,88,70),('ang',94,90,70),head=-92,headtop=True)
top+=arrow("M124 140 L124 90",dashed=False)
out['pullup']=[P(bar+hang,1,H,False),P(bar+top,2,H,False)]

open('batch2_out.py','w').write('OUT='+repr(out))
print({k:len(v) for k,v in out.items()})
