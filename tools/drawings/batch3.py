from fig import *
import front as FR
out={}
GRAY="#6f7a86"; DARK="#2c333c"
def P(body,n,H,floor=True,w=160,br=14,y0=0): return panel(w,H-y0,body,n,(H-10) if floor else None,y0,br)
def ret(txt,H,w=160):
    yc=H/2; a=arrow(f"M{w/2+38} {yc-20} A 38 38 0 1 1 {w/2-34} {yc}",dashed=False)
    return panel(w,H,a+f'<text x="{w/2}" y="{yc+62}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="22" font-weight="700" fill="{ARROW}">{txt}</text>')
def db(c): return (f'<rect x="{c[0]-11:.1f}" y="{c[1]-4:.1f}" width="22" height="8" rx="3" fill="{BG}" stroke="{BG}" stroke-width="3"/>'
                   f'<rect x="{c[0]-11:.1f}" y="{c[1]-5:.1f}" width="7" height="10" rx="2" fill="{KB}"/><rect x="{c[0]+4:.1f}" y="{c[1]-5:.1f}" width="7" height="10" rx="2" fill="{KB}"/>'
                   f'<line x1="{c[0]-4:.1f}" y1="{c[1]:.1f}" x2="{c[0]+4:.1f}" y2="{c[1]:.1f}" stroke="{KB}" stroke-width="3"/>')
STAND=(('ang',90,90,0),('ang',91,90,0))
OH=('ang',-91,-91); OHB=(-9,2)

# ---------- KB jump squat: squat with bell at chest -> jump ----------
H=200
j1,_=figure((60,156),-68,('ik',(98,130),1),('ik',(96,131),1),('ik',(88,186),-1,0),('ik',(84,186),-1,0),head=-75,bells=[('N',(4,10))])
j2,_=figure((78,104),-88,('ik',(96,62),1),('ik',(94,63),1),('ang',92,92,62),('ang',90,92,62),bells=[('N',(4,10))])
out['kb-jump-squat']=[P(j1+arrow("M130 120 L130 160"),1,H),P(j2+arrow("M130 170 L130 120",dashed=False),2,H)]

# ---------- Bottoms-up press: bell upside down above the fist ----------
FREE=('ang',64,-112)
b1,_=figure((76,121),-90,('ang',80,-88),FREE,*STAND,bells=[('N',(0,-12))],headtop=False)
b2,_=figure((76,121),-90,('ang',-90,-90),FREE,*STAND,head=-94,bells=[('N',(0,-12))],headtop=True)
out['bottoms-up']=[P(b1+arrow("M126 110 L126 60",dashed=False),1,H),P(b2,2,H)]

# ---------- Renegade row: plank on two bells, row one ----------
H=160
def ren(row):
    hip=(75,106)
    aN=('ik',(98,100),1) if row else ('ik',(111,131),-1)
    b,_=figure(hip,-37,aN,('ik',(110,131),-1),('ang',143,143,80),('ang',144,143,80),head=-30,
               bells=[('F',(0,10)),('N',(0,10))])
    return b
out['renegade-row']=[P(ren(False),1,H),P(ren(True)+arrow("M138 120 L138 88",dashed=False),2,H)]

# ---------- Toes-to-bar: arch, hollow, toes to the bar ----------
H=200
bar=f'<line x1="20" y1="24" x2="140" y2="24" stroke="{GRAY}" stroke-width="2" opacity=".5"/><circle cx="80" cy="24" r="5" fill="{GRAY}"/>'
def hangfig(sh,tang,legs,head=None):
    hip=(sh[0]-44*math.cos(math.radians(tang)), sh[1]-44*math.sin(math.radians(tang)))
    rel=(80-sh[0],24-sh[1]); arm=('pts',(rel[0]/2,rel[1]/2),rel)
    b,_=figure(hip,tang,arm,arm,legs[0],legs[1],head=head,headtop=True); return b
t1=hangfig((86,74),-80,(('ang',106,114,80),('ang',104,112,80)))
t2=hangfig((74,74),-102,(('ang',70,66,40),('ang',72,68,40)))
t3=hangfig((64,72),-140,(('ang',-98,-98,-98),('ang',-96,-98,-98)),head=-120)
out['toes-to-bar']=[P(bar+t1,1,H,False),P(bar+t2,2,H,False),P(bar+t3+arrow("M128 150 Q 136 90 110 50"),3,H,False)]

# ---------- Rope climb ----------
rope=lambda: f'<line x1="98" y1="0" x2="98" y2="200" stroke="{KB}" stroke-width="5"/>'
r1,_=figure((74,124),-86,('ik',(98,34),-1),('ik',(98,52),-1),('ang',-14,96,0),('ang',-10,98,0),head=-80,headtop=True)
r2,_=figure((80,112),-88,('ik',(98,14),-1),('ik',(98,30),-1),('ang',82,96,-10),('ang',86,94,-10),head=-80,headtop=True)
r2+=f'<path d="M 98 176 Q 88 186 100 190" fill="none" stroke="{KB}" stroke-width="5"/>'
out['rope-climb']=[P(rope()+r1,1,H,False),P(rope()+r2+arrow("M130 120 L130 70",dashed=False),2,H,False)]

# ---------- Wall walk ----------
wall=f'<line x1="12" y1="0" x2="12" y2="190" stroke="{GRAY}" stroke-width="5"/>'
def ww(sh,tang,lang,hand,head):
    hip=(sh[0]+44*math.cos(math.radians(tang)), sh[1]+44*math.sin(math.radians(tang)))
    arm=('ik',hand,-1)
    b,_=figure(hip,(tang+180),arm,arm,('ang',lang,lang,180),('ang',lang+2,lang,180),head=head,headtop=True)
    return b
w1=ww((130,134),171.5,171.5,(132,186),20)
w2=ww((62,135),-130,-104,(64,186),80)
w3=ww((34,135),-94,-96,(36,186),92)
out['wall-walk']=[P(wall+w1,1,H),P(wall+w2+arrow("M40 30 L40 6",dashed=False)+arrow("M110 176 L82 176",dashed=False),2,H),P(wall+w3,3,H)]

# ---------- Devil press (two dumbbells) ----------
d1,_=figure((76,180),0,('pts',(-8,-12),(2,4)),('pts',(-9,-11),(1,4)),('ang',180,180,60),('ang',181,180,60),head=-8)
d1=f'{db((122,186))}'+d1
d2,_=figure((64,128),-32,('ang',124,124),('ang',122,122),('ik',(84,186),-1,0),('ik',(80,186),-1,0),head=-22)
p2=_ if False else None
d2+=db((60,163))+arrow("M60 106 L36 110")
d3,_=figure((76,121),-90,('ang',-93,-91),('ang',-91,-90),*STAND,head=-90,headtop=True)
d3+=db((72,20))+arrow("M128 170 L128 110",dashed=False)
out['devil-press']=[P(d1,1,H),P(d2,2,H),P(d3,3,H),ret("3 → 1",H)]

# ---------- SkiErg ----------
tower=(f'<rect x="138" y="6" width="14" height="184" rx="3" fill="{DARK}" stroke="{GRAY}" stroke-width="3"/>'
       f'<circle cx="138" cy="18" r="4" fill="{GRAY}"/>')
s1,p1=figure((86,121),-90,('ik',(114,40),1),('ik',(112,42),1),*STAND,head=-86)
s1=tower+f'<line x1="138" y1="18" x2="114" y2="40" stroke="{GRAY}" stroke-width="2"/>'+s1
s2,p2=figure((80,130),-50,('ang',102,100),('ang',100,98),('ik',(94,186),-1,0),('ik',(90,186),-1,0),head=-40)
hand=p2['aN'][2]
s2=tower+f'<line x1="138" y1="18" x2="{hand[0]:.1f}" y2="{hand[1]:.1f}" stroke="{GRAY}" stroke-width="2"/>'+s2+arrow("M40 90 L40 140")
out['ski-erg']=[P(s1,1,H),P(s2,2,H),ret("2 → 1",H)]

# ---------- Sumo deadlift high pull (side) ----------
sd1,_=figure((50,148),-52,('ik',(80,170),-1),('ik',(79,170),-1),('ik',(74,186),-1,0),('ik',(70,186),-1,0),head=-36,bells=[('N',(0,9))])
sd2,_=figure((76,121),-90,('pts',(-9,-5),(12,7)),('pts',(-8,-6),(13,7)),*STAND,bells=[('N',(0,10))])
out['sdhp']=[P(sd1+arrow("M120 160 L120 120",dashed=False),1,H),P(sd2,2,H)]

# ---------- Air squat ----------
H=160
a1,_=figure((76,81),-90,('ang',92,90),('ang',94,90),*STAND)
a2,_=figure((58,116),-62,('ang',-6,-4),('ang',-4,-2),('ik',(88,146),-1,0),('ik',(84,146),-1,0),head=-75)
out['air-squat']=[P(a1+arrow("M128 70 L128 120"),1,H),P(a2+arrow("M138 130 L138 80",dashed=False),2,H)]

# ---------- Sit-up (AbMat, butterfly legs) ----------
mat=f'<path d="M 70 146 L 96 146 L 92 138 Z" fill="{GRAY}"/>'
u1,_=figure((100,140),182,('ang',178,180),('ang',176,180),('ik',(136,146),-1,0),('ik',(132,146),-1,0),head=182)
u2,_=figure((100,140),-58,('ik',(140,146),-1),('ik',(138,146),-1),('ik',(136,146),-1,0),('ik',(132,146),-1,0),head=-45)
out['sit-up']=[P(mat+u1,1,H),P(mat+u2+f'<path d="M 72 104 A 40 40 0 0 1 112 82" fill="none" stroke="{ARROW}" stroke-width="3" stroke-dasharray="5 4" marker-end="url(#ah)"/>',2,H)]

# ---------- Single-under ----------
H=180
su,_=figure((80,104),-90,('ang',100,20),('ang',98,22),('ang',92,90,62),('ang',89,90,62))
rope2=f'<ellipse cx="86" cy="98" rx="28" ry="72" fill="none" stroke="{KB}" stroke-width="3"/>'
spin1=(f'<path d="M 128 46 A 50 60 0 0 1 128 150" fill="none" stroke="{ARROW}" stroke-width="3" marker-end="url(#ah)"/>'
       f'<text x="150" y="104" text-anchor="end" font-family="system-ui,sans-serif" font-size="20" font-weight="700" fill="{ARROW}">1×</text>')
out['single-under']=[P(rope2+su+spin1,None,H)]

# ---------- V-ups (wider panels so the body fits lying down) ----------
v1,_=figure((110,134),180,('ang',180,180),('ang',181,180),('ang',0,0,-80),('ang',-1,0,-80))
v2,_=figure((100,134),-132,('ang',-38,-38),('ang',-36,-36),('ang',-48,-48,-48),('ang',-46,-48,-48),head=-125)
out['v-ups']=[panel(200,150,v1,1,140,0,14),panel(200,150,v2+arrow("M40 60 Q 60 30 90 26"),2,140,0,14)]

# ---------- Arch rock (prone): rocked onto the chest / onto the thighs ----------
def arch(tilt):
    # tilt>0: legs higher (rocked onto chest); tilt<0: chest higher
    cxp=150; base=110
    sh=(104,base-8+tilt*0.6); hip=(176,base-6-tilt*0.6); hand=(52,base-26+tilt*1.4); toe=(250,base-24-tilt*1.4)
    knee=((hip[0]+toe[0])/2,(hip[1]+toe[1])/2+3)
    o=seg([sh,hand],FAR,6.5)+seg([hip,toe],FAR,7)
    t=f'M{sh[0]:.1f} {sh[1]:.1f} Q 140 {base+8:.1f} {hip[0]:.1f} {hip[1]:.1f}'
    o+=f'<path d="{t}" fill="none" stroke="{BG}" stroke-width="15" stroke-linecap="round"/><path d="{t}" fill="none" stroke="{NEAR}" stroke-width="11" stroke-linecap="round"/>'
    o+=seg([hip,knee,toe],NEAR,7.5,True)
    hd=(sh[0]-15,sh[1]+3)
    o+=f'<circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="11" fill="{BG}"/><circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="9" fill="{NEAR}"/>'
    o+=f'<path d="M{hd[0]-3.5:.1f} {hd[1]+7:.1f} L{hd[0]+3.5:.1f} {hd[1]+7:.1f} L{hd[0]:.1f} {hd[1]+13:.1f} Z" fill="{NEAR}"/>'
    o+=seg([sh,hand],NEAR,7,True)
    cx0=150-tilt*1.6
    o+=f'<line x1="{cx0-18:.1f}" y1="{base+10}" x2="{cx0+18:.1f}" y2="{base+10}" stroke="{KB}" stroke-width="4"/>'
    return o
out['arch-rock']=[panel(320,130,'<g transform="translate(10,0)">'+arch(0)+arrow2('M100 40 Q 150 18 200 40')+'</g>',None,120)]

# ---------- Farmer's carry (side): bell in each hand, walking ----------
H=160
walk=(('ang',78,98,0),('ang',104,90,0))
fc,_=figure((76,81),-90,('ang',92,90),('ang',92,90),*walk,bells=[('F',(0,12)),('N',(0,12))])
out['farmer']=[P(fc+arrow("M114 120 L146 120",dashed=False),None,H)]

# ---------- Windmill: only a front view makes sense ----------
def windmill(stage):
    F2=190; cx=80
    hy=F2-4-62
    aR=(cx-26,F2-4); aL=(cx+26,F2-4)
    if stage==1:
        hc=(cx,hy); ang=-90
    else:
        hc=(cx-10,hy+6); ang=-30
    nx=hc[0]+44*math.cos(math.radians(ang)); ny=hc[1]+44*math.sin(math.radians(ang))
    px,py=math.cos(math.radians(ang+90))*14, math.sin(math.radians(ang+90))*14
    sR=(nx+px,ny+py) if stage==2 else (nx-14,ny); sL=(nx-px,ny-py) if stage==2 else (nx+14,ny)
    # make sure the bell shoulder (his right = viewer left) is the upper one in stage 2
    if stage==2 and sR[1]>sL[1]: sR,sL=sL,sR
    hR=(hc[0]-8,hc[1]); hL=(hc[0]+8,hc[1])
    kR=((hR[0]+aR[0])/2,(hR[1]+aR[1])/2); kL=((hL[0]+aL[0])/2,(hL[1]+aL[1])/2)
    o=[seg([hR,kR,aR,(aR[0]-7,aR[1])],NEAR,7.5,True), seg([hL,kL,aL,(aL[0]+8,aL[1]-2)],NEAR,7.5,True)]
    d=f"M{sR[0]:.1f} {sR[1]:.1f} L{sL[0]:.1f} {sL[1]:.1f} L{hL[0]+0:.1f} {hL[1]:.1f} L{hR[0]:.1f} {hR[1]:.1f} Z"
    o.append(f'<path d="{d}" fill="{BG}" stroke="{BG}" stroke-width="10" stroke-linejoin="round"/><path d="{d}" fill="{NEAR}" stroke="{NEAR}" stroke-width="6" stroke-linejoin="round"/>')
    hd=(nx+15*math.cos(math.radians(ang)), ny+15*math.sin(math.radians(ang)))
    o.append(f'<circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="11" fill="{BG}"/><circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="9" fill="{NEAR}"/>')
    hand=(sR[0],sR[1]-51); o.insert(0,kb(hand,(hand[0]-7,hand[1]+5)))
    o.append(seg([sR,(sR[0],sR[1]-25),hand],NEAR,7,True))
    if stage==1: free=[sL,(sL[0]+5,sL[1]+24),(sL[0]+6,sL[1]+48)]
    else: free=[sL,(sL[0]+6,sL[1]+24),(cx+20,F2-36)]
    o.append(seg(free,NEAR,7,True))
    return "".join(o)
out['windmill']=[panel(160,200,windmill(1),1,190,0,14),panel(160,200,windmill(2)+arrow("M130 60 Q 140 100 120 140"),2,190,0,14)]

open('batch3_out.py','w').write('OUT='+repr(out))
print({k:len(v) for k,v in out.items()})
