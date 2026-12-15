import math
NEAR="#e9edf1"; FAR="#6f7a86"; KB="#c8f169"; ARROW="#ffb86b"; FLOOR="#3a434e"
L=dict(neck=15, torso=44, ua=26, fa=25, th=33, sh=32, ft=10)

def P(p,ang,l): a=math.radians(ang); return (p[0]+l*math.cos(a), p[1]+l*math.sin(a))
def ang(a,b): return math.degrees(math.atan2(b[1]-a[1], b[0]-a[0]))
def dist(a,b): return math.hypot(b[0]-a[0], b[1]-a[1])
def ik(a, t, l1, l2, bend):
    """2-link IK from a to target t. bend=+1/-1 chooses side. Returns (mid, end)."""
    d=min(dist(a,t), l1+l2-0.01); d=max(d, abs(l1-l2)+0.01)
    base=ang(a,t)
    c=(l1*l1+d*d-l2*l2)/(2*l1*d); c=max(-1,min(1,c))
    off=math.degrees(math.acos(c))
    mid=P(a, base+bend*off, l1)
    end=P(a, base, d)
    return mid,end

BG="#1a1f25"
def seg(pts, color, w, outline=False):
    d="M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in pts)
    o=f'<path d="{d}" fill="none" stroke="{BG}" stroke-width="{w+4}" stroke-linecap="round" stroke-linejoin="round"/>' if outline else ""
    return o+f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def kb(hand, c, r=8.5):
    """kettlebell: handle ring near the hand, bell body at c"""
    dx,dy=c[0]-hand[0],c[1]-hand[1]; n=math.hypot(dx,dy) or 1
    ring=(hand[0]+dx/n*4, hand[1]+dy/n*4)
    return (f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r+2}" fill="{BG}"/>'
            f'<circle cx="{ring[0]:.1f}" cy="{ring[1]:.1f}" r="5.5" fill="none" stroke="{KB}" stroke-width="3"/>'
            f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r}" fill="{KB}"/>')

def figure(hip, torso, armN, armF, legN, legF, head=None, bells=(), extra_far="", extra="", headtop=False):
    """arm/leg spec: ('ang',a1,a2[,a3]) angles, or ('ik',target,bend[,footang])"""
    sh=P(hip,torso,L['torso'])
    hd=P(sh, torso if head is None else head, L['neck'])
    def arm(spec):
        if spec[0]=='ang': e=P(sh,spec[1],L['ua']); h=P(e,spec[2],L['fa'])
        elif spec[0]=='pts': e=(sh[0]+spec[1][0],sh[1]+spec[1][1]); h=(sh[0]+spec[2][0],sh[1]+spec[2][1])  # foreshortened arm
        else: e,h=ik(sh,spec[1],L['ua'],L['fa'],spec[2])
        return [sh,e,h]
    def leg(spec):
        if spec[0]=='ang':
            k=P(hip,spec[1],L['th']); a=P(k,spec[2],L['sh']); fa=spec[3]
        else:
            k,a=ik(hip,spec[1],L['th'],L['sh'],spec[2]); fa=spec[3]
        t=P(a,fa,L['ft'])
        return [hip,k,a,t]
    aN,aF,lN,lF=arm(armN),arm(armF),leg(legN),leg(legF)
    out=[extra_far, seg(lF,FAR,7), seg(aF,FAR,6.5),
         seg([hip,sh],NEAR,11,True), f'<circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="11" fill="{BG}"/><circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="9" fill="{NEAR}"/>',
         seg(lN,NEAR,7.5,True)]
    for hand_i,c in bells:  # draw bells before near arm so the arm sits on top
        h={'N':aN[2],'F':aF[2]}[hand_i]; out.append(kb(h,(h[0]+c[0],h[1]+c[1])))
    out.append(seg(aN,NEAR,7,True))
    if headtop: out.append(f'<circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="11" fill="{BG}"/><circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="9" fill="{NEAR}"/>')
    out.append(extra)
    return "".join(out), dict(sh=sh,hd=hd,aN=aN,aF=aF,lN=lN,lF=lF)

def arrow(d, dashed=True):
    da=' stroke-dasharray="5 4"' if dashed else ''
    return f'<path d="{d}" fill="none" stroke="{ARROW}" stroke-width="3" stroke-linecap="round"{da} marker-end="url(#ah)"/>'
def arrow2(d, dashed=True):
    da=' stroke-dasharray="5 4"' if dashed else ''
    return f'<path d="{d}" fill="none" stroke="{ARROW}" stroke-width="3" stroke-linecap="round"{da} marker-start="url(#ahs)" marker-end="url(#ah)"/>'

DEFS=(f'<defs><marker id="ah" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto">'
      f'<path d="M0 0 L10 5 L0 10 z" fill="{ARROW}"/></marker>'
      f'<marker id="ahs" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto-start-reverse">'
      f'<path d="M0 0 L10 5 L0 10 z" fill="{ARROW}"/></marker></defs>')

def panel(w,h,body,num=None,floor=None,y0=0,br=10):
    f=f'<line x1="6" y1="{floor}" x2="{w-6}" y2="{floor}" stroke="{FLOOR}" stroke-width="2.5" stroke-linecap="round"/>' if floor else ""
    c=br+4; fs=br*1.2
    n=(f'<circle cx="{c}" cy="{y0+c}" r="{br}" fill="#2c333c"/><text x="{c}" y="{y0+c+fs*0.36:.1f}" text-anchor="middle" '
       f'font-family="system-ui,sans-serif" font-size="{fs:.0f}" font-weight="700" fill="#c9d1d9">{num}</text>') if num else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 {y0} {w} {h}" role="img">{DEFS}{f}{body}{n}</svg>'
