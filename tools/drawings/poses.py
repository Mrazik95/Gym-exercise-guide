from fig import *
F=150
out={}

# ---------- Kettlebell swing ----------
# 1: hike — hips back, torso ~40° up, forearms against inner thighs, bell behind
hip=(64,88)
b1,p=figure(hip,-32,('ang',124,124),('ang',121,121),('ik',(84,146),-1,0),('ik',(80,146),-1,0),
            head=-22,bells=[('N',(-10,5))])
a1=arrow("M60 66 L36 70") # hips back
# 2: top — standing tall, arms ~horizontal, bell floats
hip2=(76,81)
b2,p2=figure(hip2,-90,('ang',-4,-4),('ang',-2,-2),('ang',90,90,0),('ang',91,90,0),bells=[('N',(10,-1))])
a2=arrow("M60 112 C 70 150, 130 120, 128 60")+arrow("M58 81 L74 81",dashed=False)
out['kb-swing']=[panel(160,160,b1+a1,1,F),panel(160,160,b2+a2,2,F)]

# ---------- Goblet squat ----------
hip=(76,81)
b1,p=figure(hip,-90,('ik',(98,56),1),('ik',(96,57),1),('ang',90,90,0),('ang',91,90,0),bells=[('N',(4,10))])
b1+=arrow("M118 60 L118 110")
hip=(60,116)
b2,p=figure(hip,-68,('ik',(98,90),1),('ik',(96,91),1),('ik',(88,146),-1,0),('ik',(84,146),-1,0),
            head=-75,bells=[('N',(4,10))])
b2+=arrow("M130 120 L130 70")
out['goblet-squat']=[panel(160,160,b1,1,F),panel(160,160,b2,2,F)]

# ---------- Hollow rock ----------
F2=112
def hollow():
    sh=(112,92); hip=(186,100); toe=(262,70); hand=(48,70)
    hd=(97,73)
    knee=((hip[0]+toe[0])/2-4,(hip[1]+toe[1])/2+1)
    out=seg([sh,hand],FAR,6.5)+seg([hip,(toe[0]-4,toe[1]+3)],FAR,7)
    t=f'M{sh[0]} {sh[1]} Q 150 114 {hip[0]} {hip[1]}'
    out+=f'<path d="{t}" fill="none" stroke="{BG}" stroke-width="15" stroke-linecap="round"/><path d="{t}" fill="none" stroke="{NEAR}" stroke-width="11" stroke-linecap="round"/>'
    out+=seg([hip,knee,toe],NEAR,7.5,True)
    out+=f'<circle cx="{hd[0]}" cy="{hd[1]}" r="11" fill="{BG}"/><circle cx="{hd[0]}" cy="{hd[1]}" r="9" fill="{NEAR}"/>'
    out+=f'<path d="M{hd[0]-3.5} {hd[1]-7} L{hd[0]+3.5} {hd[1]-7} L{hd[0]} {hd[1]-13} Z" fill="{NEAR}"/>'
    out+=seg([sh,(hand[0]+3,hand[1]+2)],NEAR,7,True)
    return out
contact=f'<line x1="128" y1="{F2}" x2="176" y2="{F2}" stroke="{KB}" stroke-width="4" stroke-linecap="round"/>'
rock=arrow2("M100 40 Q 160 18 220 40")
out['hollow-rock']=[panel(320,130,contact+hollow()+rock,None,F2)]

# ---------- Turkish get-up ----------
G=172; FL=175
def tg(body,num,y0=0): return panel(180,180-y0,body,num,FL,y0,15)
up=('ang',-93,-93); bell=[('N',(-9,0))]
P_=[]
# 1 lying, bell pressed
hip=(104,165)
b,_=figure(hip,180,up,('ang',8,4),('ik',(132,G),-1,0),('ang',-2,-2,-80),head=180,bells=bell,headtop=True)
P_.append(tg(b,"1",62))
# 2a roll to elbow
b,_=figure(hip,-150,up,('ang',84,0),('ik',(132,G),-1,0),('ang',-2,-2,-80),head=-140,bells=bell,headtop=True)
b+=arrow("M44 140 Q 40 118 54 108")
P_.append(tg(b,"2a",62))
# 2b up onto hand
b,_=figure(hip,-125,up,('ik',(68,G),1),('ik',(132,G),-1,0),('ang',-2,-2,-80),head=-128,bells=bell,headtop=True)
P_.append(tg(b,"2b",62))
# 3 bridge
sh=(72,126); hip3=(113,141)
b,_=figure(hip3,ang(hip3,sh),up,('ik',(66,G),1),('ik',(134,G),-1,0),('ik',(166,G),-1,-70),head=ang(hip3,sh)+15,bells=bell,headtop=True)
b+=arrow("M128 128 L128 104",dashed=False)
P_.append(tg(b,"3"))
# 4 sweep leg back to kneel, hand still down
hip4=(104,140)
b,_=figure(hip4,-160,up,('ik',(66,G),1),('ik',(136,G),-1,0),('ik',(72,G),-1,180),head=-150,bells=bell,headtop=True)
b+=arrow("M150 150 Q 130 186 92 162")
P_.append(tg(b,"4"))
# 5 tall half-kneeling
hip5=(100,140)
b,_=figure(hip5,-90,up,('ang',100,92),('ik',(138,G),-1,0),('ik',(68,G),-1,180),head=-100,bells=bell,headtop=True)
b+=arrow("M60 124 Q 58 96 78 86")
P_.append(tg(b,"5"))
# 6 stand
hip6=(100,107)
b,_=figure(hip6,-90,up,('ang',98,92),('ang',90,90,0),('ang',91,90,0),head=-94,bells=bell,headtop=True)
b+=arrow("M138 130 L138 90",dashed=False)
P_.append(tg(b,"6"))
# return: reverse
ret=arrow("M130 70 A 42 42 0 1 1 52 92",dashed=False)
P_.append(panel(180,180,ret+'<text x="90" y="160" text-anchor="middle" font-family="system-ui,sans-serif" font-size="22" font-weight="700" fill="#ffb86b">6 → 1</text>',None,None))
out['tgu']=P_
open('poses_out.py','w').write('OUT='+repr(out))
