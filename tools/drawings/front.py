from fig import *
# Front view: person faces the viewer. His RIGHT side is on the viewer's LEFT.
def tor(cx,sy,hy):
    pts=[(cx-14,sy),(cx+14,sy),(cx+8,hy),(cx-8,hy)]
    d="M"+" L".join(f"{x:.1f} {y:.1f}" for x,y in pts)+" Z"
    return (f'<path d="{d}" fill="{BG}" stroke="{BG}" stroke-width="10" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="{NEAR}" stroke="{NEAR}" stroke-width="6" stroke-linejoin="round"/>')
def head(c): return f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="11" fill="{BG}"/><circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="9" fill="{NEAR}"/>'
def bell(hand,c): return kb(hand,c)

def front(cx=80, floor=190, sy=None, hy=None, legs=None, armR=None, armL=None, bellR=None, bellL=None, extra="", bellTop=False):
    """legs: (kneeR, ankleR, kneeL, ankleL) absolute pts or None for straight standing.
       armR/armL: (elbow, hand) absolute pts. bellR/bellL: bell centre (drawn under the arm)."""
    hy = hy or floor-4-65; sy = sy or hy-44
    hR=(cx-8,hy); hL=(cx+8,hy); sR=(cx-14,sy); sL=(cx+14,sy)
    if legs is None:
        aR=(cx-13,floor-4); aL=(cx+13,floor-4)
        kR=((hR[0]+aR[0])/2,(hR[1]+aR[1])/2); kL=((hL[0]+aL[0])/2,(hL[1]+aL[1])/2)
    else: kR,aR,kL,aL=legs
    out=[]
    out.append(seg([hR,kR,aR,(aR[0]-7,aR[1])],NEAR,7.5,True))
    out.append(seg([hL,kL,aL,(aL[0]+7,aL[1])],NEAR,7.5,True))
    out.append(tor(cx,sy,hy))
    out.append(head((cx,sy-15)))
    def arm(s,spec,b):
        if b and not bellTop: out.append(bell(spec[1],b))
        out.append(seg([s,spec[0],spec[1]],NEAR,7,True))
        if b and bellTop: out.append(bell(spec[1],b))
    arm(sR, armR or ((cx-20,sy+24),(cx-21,sy+47)), bellR)
    arm(sL, armL or ((cx+20,sy+24),(cx+21,sy+47)), bellL)
    out.append(extra)
    return "".join(out), dict(sR=sR,sL=sL,hy=hy,sy=sy)

def rackR(cx,sy): return ((cx-19,sy+22),(cx-8,sy+4)), (cx-22,sy+11)
def rackL(cx,sy): return ((cx+19,sy+22),(cx+8,sy+4)), (cx+22,sy+11)
def ohR(cx,sy):   return ((cx-17,sy-24),(cx-18,sy-47)), (cx-26,sy-43)
def ohL(cx,sy):   return ((cx+17,sy-24),(cx+18,sy-47)), (cx+26,sy-43)

def label(txt,H): return (f'<text x="150" y="{H-18}" text-anchor="end" font-family="system-ui,sans-serif" '
                          f'font-size="15" font-weight="700" fill="{KB}">{txt}</text>')
