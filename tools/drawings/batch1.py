from fig import *
out={}
STAND=(('ang',90,90,0),('ang',91,90,0))
def RACK(): return ('ang',80,-80)
RB=(8,8)          # rack bell offset
OH=('ang',-91,-91); OHB=(-9,2)
def std(dy): return (76,81+dy)
BR=[10]
def P2(body,n,H): return panel(160,H,body,n,H-10,0,BR[0])
def ret(txt,H):
    a=arrow(f"M118 {H/2-20} A 38 38 0 1 1 46 {H/2}",dashed=False)
    return panel(160,H,a+f'<text x="80" y="{H/2+62}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="22" font-weight="700" fill="{ARROW}">{txt}</text>')

# hinge bottom with bell on floor between feet (deadlift / gorilla row)
def hinge_floor(dy=0, armN=None, armF=None, bells=None, extra=""):
    hip=(34,105+dy)
    aN=armN or ('ik',(78,133+dy),-1); aF=armF or ('ik',(77,133+dy),-1)
    return figure(hip,-30,aN,aF,('ang',15,90,0),('ang',17,90,0),head=-22,
                  bells=bells if bells is not None else [('N',(0,9))],extra=extra)[0]

# ---- KB deadlift
b1=hinge_floor()
b2,_=figure(std(0),-90,('ang',86,86),('ang',87,87),*STAND,bells=[('N',(0,12))])
b2+=arrow("M50 81 L68 81",dashed=False)+arrow("M118 128 L118 92")
b1+=arrow("M116 128 L116 96")
out['kb-deadlift']=[P2(b1,1,160),P2(b2,2,160)]

# ---- one-arm swing
hip=(64,88)
b1,_=figure(hip,-32,('ang',124,124),('ang',128,128),('ik',(84,146),-1,0),('ik',(80,146),-1,0),head=-22,bells=[('N',(-10,5))])
b1+=arrow("M60 66 L36 70")
b2,_=figure(std(0),-90,('ang',-4,-4),('ang',2,2),*STAND,bells=[('N',(10,-1))])
b2+=arrow("M60 112 C 70 150, 130 120, 128 60")+arrow("M58 81 L74 81",dashed=False)
out['kb-swing-1h']=[P2(b1,1,160),P2(b2,2,160)]

BR[0]=14
# ---- clean (hike -> close pull -> rack)
b1,_=figure(hip,-32,('ang',124,124),('ang',128,128),('ik',(84,146),-1,0),('ik',(80,146),-1,0),head=-22,bells=[('N',(-10,5))])
b2,_=figure((74,84),-88,('ang',112,8),('ang',60,50),('ik',(78,146),-1,0),('ik',(74,146),-1,0),bells=[('N',(3,11))])
b2+=arrow("M112 112 L112 62")
b3,_=figure(std(0),-90,RACK(),('ang',96,92),*STAND,bells=[('N',RB)])
out['kb-clean']=[P2(b1,1,160),P2(b2,2,160),P2(b3,3,160)]

# squat (rack) bottom, used by squat clean / front squat
def squat_rack(dy=0,armF=('ang',96,92)):
    return figure((60,116+dy),-72,('ang',56,-72),armF,('ik',(88,146+dy),-1,0),('ik',(84,146+dy),-1,0),head=-80,bells=[('N',(4,11))])[0]

# ---- squat clean (hike -> rack -> squat)
h2hike,_=figure((64,88),-32,('ang',124,124),('ang',122,122),('ik',(84,146),-1,0),('ik',(80,146),-1,0),head=-22,bells=[('N',(-10,5))])
gob1,_=figure(std(0),-90,('ik',(98,56),1),('ik',(96,57),1),*STAND,bells=[('N',(4,10))])
gob2,_=figure((60,116),-68,('ik',(98,90),1),('ik',(96,91),1),('ik',(88,146),-1,0),('ik',(84,146),-1,0),head=-75,bells=[('N',(4,10))])
out['squat-clean-kb']=[P2(h2hike,1,160),P2(gob1+arrow("M112 112 L112 62"),2,160),P2(gob2+arrow("M134 70 L134 120"),3,160)]

BR[0]=10
# ---- front squat
fs1,_=figure(std(0),-90,RACK(),RACK(),*STAND,bells=[('N',RB)])
fs1+=arrow("M128 70 L128 120")
fs2=squat_rack(armF=('ang',56,-84))+arrow("M134 120 L134 70")
out['kb-front-squat']=[P2(fs1,1,160),P2(fs2,2,160)]

BR[0]=14
BR[0]=14
# ---- press / push press / jerk / long cycle / carries use taller panels
H=200; D=40
BR[0]=10
rack=lambda n,extra="": P2(figure(std(D),-90,RACK(),('ang',96,92),*STAND,bells=[('N',RB)])[0]+extra,n,H)
over=lambda n,extra="",legs=STAND,hip=None: P2(figure(hip or std(D),-90,OH,('ang',96,92),*legs,head=-94,bells=[('N',OHB)],headtop=True)[0]+extra,n,H)
out['kb-press']=[rack(1,arrow("M120 110 L120 60",dashed=False)),over(2)]
BR[0]=14

dip_legs=(('ik',(78,186),-1,0),('ik',(74,186),-1,0))
dip=lambda n,armN,bell,extra="",hipy=88: P2(figure((73,hipy+D),-90,armN,('ang',96,92),*dip_legs,head=-94 if armN==OH else None,bells=[('N',bell)],headtop=armN==OH)[0]+extra,n,H)
out['kb-push-press']=[rack(1),dip(2,RACK(),RB,arrow("M120 120 L120 150")),
                      over(3,arrow("M128 170 L128 120",dashed=False))]

# jerk: rack, dip, bump (on toes, bell launched), second dip with lockout, fixation
toes=(('ang',90,92,-60),('ang',91,92,-60))
bump=P2(figure((76,78+D),-90,('ang',70,-80),('ang',96,92),*toes,bells=[('N',(2,-6))])[0]+arrow("M124 150 L124 100",dashed=False),3,H)
out['kb-jerk']=[rack(1),dip(2,RACK(),RB,arrow("M120 120 L120 150")),bump,
                dip(4,OH,OHB,arrow("M128 150 L128 176"),hipy=95),over(5)]

# long cycle: backswing, rack, overhead, back
hk,_=figure((64,88+D),-32,('ang',124,124),('ang',128,128),('ik',(84,186),-1,0),('ik',(80,186),-1,0),head=-22,bells=[('N',(-10,5))])
pull,_=figure((74,84+D),-88,('ang',112,8),('ang',60,50),('ik',(78,186),-1,0),('ik',(74,186),-1,0),bells=[('N',(3,11))])
out['long-cycle']=[P2(hk,1,H),P2(pull+arrow("M112 152 L112 102"),2,H),rack(3),dip(4,RACK(),RB,arrow("M120 120 L120 150")),
                   P2(figure((76,78+D),-90,('ang',70,-80),('ang',96,92),*toes,bells=[('N',(2,-6))])[0]+arrow("M124 150 L124 100",dashed=False),5,H),
                   dip(6,OH,OHB,arrow("M128 150 L128 176"),hipy=95),over(7),ret("7 → 3 → 1",H)]

# carries: suitcase, rack, overhead — walking
walk=(('ang',78,98,0),('ang',104,90,0))
wa=arrow("M114 160 L146 160",dashed=False)
wa1=arrow("M114 120 L146 120",dashed=False)
out['kb-suitcase-carry']=[P2(figure(std(0),-90,('ang',92,90),('ang',92,90),*walk,bells=[('N',(0,12))])[0]+wa1,None,160)]
out['kb-rack-carry']=[P2(figure(std(0),-90,RACK(),('ang',96,92),*walk,bells=[('N',RB)])[0]+wa1,None,160)]
out['kb-overhead-carry']=[over(None,wa,legs=walk)]

BR[0]=10
# ---- racked reverse lunge
l2,_=figure((65,114),-90,RACK(),('ang',96,92),('ang',0,90,0),('ik',(33,141),-1,40),bells=[('N',RB)])
l2+=arrow("M30 108 L30 132")
out['kb-racked-lunge']=[P2(figure(std(0),-90,RACK(),('ang',96,92),*STAND,bells=[('N',RB)])[0],1,160),P2(l2,2,160)]

# ---- single-leg RDL (stand on far leg, bell in near hand)
s1,_=figure((76,81),-90,('ang',88,88),('ang',96,92),('ang',96,88,0),('ang',90,90,0),bells=[('N',(0,12))])
s2,_=figure((80,87),-8,('ang',90,90),('ang',95,92),('ang',172,172,100),('ik',(82,146),-1,0),head=-4,bells=[('N',(0,12))])
s2+=arrow("M62 52 Q 86 34 112 50")
out['kb-sl-rdl']=[P2(s1,1,160),P2(s2,2,160)]

# ---- gorilla row
g1=hinge_floor(bells=[('F',(0,9)),('N',(0,9))])
g2=hinge_floor(armN=('ik',(58,104),1),bells=[('F',(0,10)),('N',(0,11))],extra=arrow("M110 124 L110 92",dashed=False))
out['gorilla-row']=[P2(g1,1,160),P2(g2,2,160)]

# ---- halo (bell upside down by the horns)
h1,_=figure(std(0),-90,('ik',(92,42),1),('ik',(90,43),1),*STAND,bells=[('N',(2,-11))])
h2,_=figure(std(0),-90,('ik',(64,22),-1),('ik',(66,24),-1),*STAND,head=-90,bells=[('N',(-2,-10))],headtop=True)
ring=f'<path d="M 46 30 A 34 11 0 1 0 108 24" fill="none" stroke="{ARROW}" stroke-width="3" stroke-dasharray="5 4" marker-end="url(#ah)"/>'
ring1=f'<path d="M 48 28 A 34 11 0 1 0 110 22" fill="none" stroke="{ARROW}" stroke-width="3" stroke-dasharray="5 4" marker-end="url(#ah)"/>'
out['halo']=[P2(h1+ring1,None,160)]

open('batch1_out.py','w').write('OUT='+repr(out))
print({k:len(v) for k,v in out.items()})

# ---- KB snatch: hike -> high pull (elbow leads, bell close) -> punch through -> lockout -> back
BR[0]=14
sn1=hk
hp,_=figure((75,82+D),-90,('pts',(-9,1),(16,-3)),('ang',70,60),('ik',(76,186),-1,0),('ik',(72,186),-1,0),bells=[('N',(7,7))])
hp+=arrow("M118 160 Q 124 120 112 96")
pt,_=figure((76,81+D),-90,('ang',-58,-80),('ang',96,92),*STAND,head=-96,bells=[('N',(-4,-9))],headtop=True)
pt+=f'<path d="M 112 52 A 12 12 0 1 1 96 40" fill="none" stroke="{ARROW}" stroke-width="3" marker-end="url(#ah)"/>'
out['kb-snatch']=[P2(sn1,1,H),P2(hp,2,H),P2(pt,3,H),over(4),ret("4 → 1",H)]
out['half-snatch']=[P2(hk,1,H),P2(hp,2,H),P2(pt,3,H),over(4),rack(5),ret('5 → 1',H)]
open('batch1_out.py','w').write('OUT='+repr(out))
out['half-snatch']=[P2(hk,1,H),P2(hp,2,H),P2(pt,3,H),over(4),rack(5),ret('5 → 1',H)]
open('batch1_out.py','w').write('OUT='+repr(out))
