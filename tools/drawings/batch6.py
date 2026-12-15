from fig import *
out={}
GRAY="#6f7a86"; DARK="#2c333c"
def P(body,n,H,floor=True,br=14,y0=0): return panel(160,H-y0,body,n,(H-10) if floor else None,y0,br)
def plate(c,r=16): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{KB}" fill-opacity=".18" stroke="{KB}" stroke-width="3.5"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="3.5" fill="{KB}"/>'
def dbh(c): return (f'<rect x="{c[0]-11:.1f}" y="{c[1]-5:.1f}" width="22" height="10" rx="3" fill="{BG}"/>'
                    f'<rect x="{c[0]-11:.1f}" y="{c[1]-5:.1f}" width="7" height="10" rx="2" fill="{KB}"/><rect x="{c[0]+4:.1f}" y="{c[1]-5:.1f}" width="7" height="10" rx="2" fill="{KB}"/>'
                    f'<line x1="{c[0]-4:.1f}" y1="{c[1]:.1f}" x2="{c[0]+4:.1f}" y2="{c[1]:.1f}" stroke="{KB}" stroke-width="3"/>')
def grip(c): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="6" fill="{BG}"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="4.5" fill="{KB}"/>'
def cable(a,b): return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{GRAY}" stroke-width="2"/>'
STAND=(('ang',90,90,0),('ang',91,90,0))
H=200

# ---- Barbell row (bent over)
def brow(up):
    arm=('ik',(70,122),1) if up else ('ik',(90,152),-1)
    b,p=figure((52,126),-35,arm,arm,('ik',(80,186),-1,0),('ik',(76,186),-1,0),head=-25)
    return b+plate(p['aN'][2])
out['row']=[P(brow(False),1,H,y0=40),P(brow(True)+arrow("M128 160 L128 124",dashed=False),2,H,y0=40)]

# ---- Lat pulldown (seated machine)
def lpd(down):
    frame=(f'<rect x="52" y="150" width="36" height="8" rx="3" fill="{GRAY}"/><line x1="68" y1="158" x2="68" y2="190" stroke="{GRAY}" stroke-width="5"/>'
           f'<rect x="96" y="132" width="18" height="9" rx="4" fill="{GRAY}"/><line x1="138" y1="4" x2="138" y2="190" stroke="{GRAY}" stroke-width="6"/>'
           f'<line x1="96" y1="8" x2="138" y2="8" stroke="{GRAY}" stroke-width="5"/><circle cx="96" cy="10" r="4" fill="{GRAY}"/>')
    arm=('pts',(-4,24),(11,1)) if down else ('ang',-80,-80)
    b,p=figure((68,146),-96,arm,arm,('ang',2,88,0),('ang',4,88,0),head=-92 if down else -96,headtop=not down)
    h=p['aN'][2]
    return frame+cable((96,10),h)+b+grip(h)
out['pulldown']=[P(lpd(False),1,H),P(lpd(True)+arrow("M30 60 L30 100"),2,H)]

# ---- Seated cable row
def crow(back):
    frame=(f'<rect x="28" y="152" width="60" height="8" rx="3" fill="{GRAY}"/><line x1="40" y1="160" x2="40" y2="190" stroke="{GRAY}" stroke-width="5"/>'
           f'<line x1="118" y1="130" x2="124" y2="160" stroke="{GRAY}" stroke-width="6"/><rect x="138" y="96" width="14" height="94" rx="3" fill="{DARK}" stroke="{GRAY}" stroke-width="3"/>'
           f'<circle cx="138" cy="140" r="4" fill="{GRAY}"/>')
    arm=('pts',(-14,20),(12,26)) if back else ('ang',12,10)
    b,p=figure((52,148),-90 if back else -82,arm,arm,('ik',(118,146),-1,-70),('ik',(116,147),-1,-70))
    h=p['aN'][2]
    return frame+cable((138,140),h)+b+grip(h)
out['cable-row']=[P(crow(False),1,H,y0=50),P(crow(True)+arrow("M110 80 L84 80",dashed=False),2,H,y0=50)]

# ---- Face pull
def fp(pulled):
    tower=f'<rect x="138" y="6" width="14" height="184" rx="3" fill="{DARK}" stroke="{GRAY}" stroke-width="3"/><circle cx="138" cy="66" r="4" fill="{GRAY}"/>'
    arm=('pts',(-6,-2),(6,-16)) if pulled else ('ang',-6,-6)
    b,p=figure((70,121),-90,arm,arm,('ang',86,94,0),('ang',96,88,0),headtop=pulled)
    h=p['aN'][2]
    return tower+cable((138,66),h)+b+f'<line x1="{h[0]:.1f}" y1="{h[1]-6:.1f}" x2="{h[0]:.1f}" y2="{h[1]+6:.1f}" stroke="{KB}" stroke-width="5"/>'
out['face-pull']=[P(fp(False),1,H),P(fp(True)+arrow("M124 100 L96 100",dashed=False),2,H)]

# ---- Biceps curl (dumbbells)
def curl(up):
    arm=('ang',92,-74) if up else ('ang',90,90)
    b,p=figure((76,121),-90,arm,arm,*STAND)
    return b+dbh(p['aN'][2])
out['curl']=[P(curl(False),1,H,y0=30),P(curl(True)+f'<path d="M 120 140 A 30 30 0 0 0 110 96" fill="none" stroke="{ARROW}" stroke-width="3" marker-end="url(#ah)"/>',2,H,y0=30)]

open('batch6_out.py','w').write('OUT='+repr(out))
print({k:len(v) for k,v in out.items()})

# ---- Front views: face pull and biceps curl
import front as FRN
FRONT6={}
def fpanel(body,n): return panel(160,170,body,n,190,30,14)
def fp_front(pulled):
    F=190; cx=80; hy=F-4-65; sy=hy-44
    if pulled: R=((cx-31,sy-3),(cx-17,sy-21)); Lf=((cx+31,sy-3),(cx+17,sy-21)); c=(cx,sy-12)
    else: R=((cx-14,sy+6),(cx-5,sy+4)); Lf=((cx+14,sy+6),(cx+5,sy+4)); c=(cx,sy)
    rope=(f'<path d="M{R[1][0]:.1f} {R[1][1]:.1f} L{c[0]} {c[1]} L{Lf[1][0]:.1f} {Lf[1][1]:.1f}" fill="none" stroke="{KB}" stroke-width="4" stroke-linejoin="round"/>'
          f'<circle cx="{c[0]}" cy="{c[1]}" r="4" fill="{GRAY}"/>')
    body,_=FRN.front(cx,F,sy=sy,hy=hy,armR=R,armL=Lf)
    return body+rope
FRONT6['face-pull']=[fpanel(fp_front(False),1),fpanel(fp_front(True)+arrow("M34 100 L22 82")+arrow("M126 100 L138 82"),2)]
def curl_front(up):
    F=190; cx=80; hy=F-4-65; sy=hy-44
    if up: R=((cx-20,sy+24),(cx-18,sy+5)); Lf=((cx+20,sy+24),(cx+18,sy+5))
    else: R=((cx-20,sy+24),(cx-21,sy+49)); Lf=((cx+20,sy+24),(cx+21,sy+49))
    body,_=FRN.front(cx,F,sy=sy,hy=hy,armR=R,armL=Lf)
    return body+dbh(R[1])+dbh(Lf[1])
FRONT6['curl']=[fpanel(curl_front(False),1),fpanel(curl_front(True)+arrow("M28 130 L28 96",dashed=False),2)]
open('batch6_front_out.py','w').write('FRONT='+repr(FRONT6))
