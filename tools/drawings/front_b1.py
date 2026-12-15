from front import *
OUT={}
def P(body,n,H,br=14): return panel(160,H,body,n,H-10,0,br)
LH=[160]
def lab(t): return label(t,LH[0])
cx=80
def geo(F): hy=F-4-65; return hy, hy-44

# ---- leg presets (return legs tuple and hip y) ----
def legs_stand(F): return None, F-4-65
def legs_dip(F,d=9):
    hy=F-4-65+d; return ((cx-13,hy+30),(cx-13,F-4),(cx+13,hy+30),(cx+13,F-4)), hy
def legs_squat(F):
    hy=F-4-38; return ((cx-27,hy+4),(cx-18,F-4),(cx+27,hy+4),(cx+18,F-4)), hy
def legs_hinge(F,w=16):
    hy=F-4-60; return ((cx-w-1,hy+30),(cx-w,F-4),(cx+w+1,hy+30),(cx+w,F-4)), hy
def legs_lunge(F):
    hy=F-4-38; return ((cx-14,hy+6),(cx-15,F-4),(cx+11,F-9),(cx+12,F-4)), hy

# arm presets relative to shoulder line sy
def rack(side,sy):   # side=-1 his right (viewer left), +1 his left
    return ((cx+side*17,sy+22),(cx+side*7,sy+3)), (cx+side*21,sy+10)
def oh(side,sy):
    return ((cx+side*17,sy-25),(cx+side*18,sy-50)), (cx+side*25,sy-45)
def hang(side,sy,dx=21): return ((cx+side*20,sy+24),(cx+side*dx,sy+49)), None
def suitcase(side,sy): return ((cx+side*21,sy+25),(cx+side*22,sy+50)), (cx+side*23,sy+61)

def fig(F, legs, sy_off=0, R=None, Lf=None, bR=None, bL=None, top=False, hy=None, sy=None, extra=""):
    lg,h=legs
    h=hy if hy is not None else h
    s=sy if sy is not None else h-44+sy_off
    body,_=front(cx,F,sy=s,hy=h,legs=lg,armR=R,armL=Lf,bellR=bR,bellL=bL,bellTop=top,extra=extra)
    return body

def std_variants(F, legsfn, arms1, arms2, top=False, **kw):
    """arms1: (R,bR) for 1KB with left hanging; arms2: both sides."""
    pass

# helpers building 1KB / 2KB figures for a given leg preset and arm preset fn
def one(F,legs,armfn,top=False,extra=""):
    lg,h=legs; sy=h-44
    R,bR=armfn(-1,sy); Lf,_=hang(+1,sy)
    return fig(F,legs,R=R,bR=bR,Lf=Lf,top=top,extra=extra)
def two(F,legs,armfn,top=False,extra=""):
    lg,h=legs; sy=h-44
    R,bR=armfn(-1,sy); Lf,bL=armfn(+1,sy)
    return fig(F,legs,R=R,bR=bR,Lf=Lf,bL=bL,top=top,extra=extra)

# hinge / hike (front): torso foreshortened, arms between legs
def hike(F,n_bells=1,hands=1):
    lg,h=legs_hinge(F); sy=h-22
    hd=(cx,sy-4)
    if n_bells==2:
        R=((cx-15,sy+20),(cx-6,h+26)); Lf=((cx+15,sy+20),(cx+6,h+26)); bR=(cx-7,h+38); bL=(cx+7,h+38)
    elif hands==2:
        R=((cx-11,sy+20),(cx-3,h+26)); Lf=((cx+11,sy+20),(cx+3,h+26)); bR=(cx,h+38); bL=None
    else:
        R=((cx-11,sy+20),(cx-2,h+26)); bR=(cx,h+38); Lf=((cx+13,sy+20),(cx+9,h+24)); bL=None
    out=[]
    kR,aR,kL,aL=lg
    out.append(seg([(cx-8,h),kR,aR,(aR[0]-7,aR[1])],NEAR,7.5,True)); out.append(seg([(cx+8,h),kL,aL,(aL[0]+7,aL[1])],NEAR,7.5,True))
    out.append(tor(cx,sy,h))
    for b,hand in ((bR,R[1]),(bL,Lf[1])):
        if b: out.append(kb(hand,b))
    out.append(seg([(cx-14,sy),R[0],R[1]],NEAR,7,True)); out.append(seg([(cx+14,sy),Lf[0],Lf[1]],NEAR,7,True))
    out.append(head(hd))
    return "".join(out)

# swing top (front): arms forward, bell in front of chest
def swing_top(F,hands=2):
    lg,h=legs_stand(F); sy=h-44
    if hands==2:
        R=((cx-11,sy+12),(cx-3,sy+14)); Lf=((cx+11,sy+12),(cx+3,sy+14))
    else:
        R=((cx-11,sy+12),(cx-3,sy+14)); Lf=((cx+15,sy+12),(cx+11,sy+15))
    return fig(F,(lg,h),R=R,Lf=Lf,bR=(cx,sy+20),top=True)

def pull_fig(F,n):
    lg,h=legs_stand(F); sy=h-44
    R=((cx-26,sy+14),(cx-11,sy+16)); bR=(cx-11,sy+27)
    if n==2: Lf=((cx+26,sy+14),(cx+11,sy+16)); bL=(cx+11,sy+27)
    else: Lf=((cx+24,sy+18),(cx+26,sy+40)); bL=None
    return fig(F,(lg,h),R=R,bR=bR,Lf=Lf,bL=bL,top=True)
def goblet(F,legs):
    lg,h=legs; sy=h-44
    R=((cx-17,sy+22),(cx-5,sy+15)); Lf=((cx+17,sy+22),(cx+5,sy+15))
    return fig(F,legs,R=R,Lf=Lf,bR=(cx,sy+25),top=True)
def bump_fig(F,n):
    lg,h=legs_stand(F); h-=4; sy=h-44
    def a(side): return ((cx+side*18,sy+12),(cx+side*10,sy-10)), (cx+side*22,sy-4)
    R,bR=a(-1)
    if n==2: Lf,bL=a(+1)
    else: Lf,bL=hang(+1,sy)
    lgs=((cx-10.5,(h+F-6)/2),(cx-13,F-7),(cx+10.5,(h+F-6)/2),(cx+13,F-7))
    return fig(F,(lgs,h),R=R,bR=bR,Lf=Lf,bL=bL,top=True)
def free_out(side,sy): return ((cx+side*22,sy+22),(cx+side*28,sy+43)), None
def one_free(F,legs,armfn,top=False):
    lg,h=legs; sy=h-44; R,bR=armfn(-1,sy); Lf,_=free_out(+1,sy)
    return fig(F,legs,R=R,bR=bR,Lf=Lf,top=top)
PAD=""
def retp(txt,H):
    a=arrow(f"M118 {H/2-20} A 38 38 0 1 1 46 {H/2}",dashed=False)
    return panel(160,H,a+f'<text x="80" y="{H/2+62}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="22" font-weight="700" fill="{ARROW}">{txt}</text>')

F=150; H=160
# ---- 2-hand swing / 1-arm swing
OUT['kb-swing']=[P(hike(F,1,2),1,H,10),P(swing_top(F,2),2,H,10)]
OUT['kb-swing-1h']=[P(hike(F,1,1),1,H,10),P(swing_top(F,1),2,H,10)]

# ---- clean: 1KB hike, rack / 2KB hike, rack
st=legs_stand(F)
OUT['kb-clean']=[P(hike(F,1,1)+lab("1 KB"),1,H),P(pull_fig(F,1)+lab("1 KB"),2,H),P(one_free(F,st,rack,True)+lab("1 KB"),3,H),
                 P(hike(F,2)+lab("2 KB"),1,H),P(pull_fig(F,2)+lab("2 KB"),2,H),P(two(F,st,rack,True)+lab("2 KB"),3,H)]
# ---- squat clean & front squat: rack, squat (1KB / 2KB)
sq=legs_squat(F)
fs=[P(one(F,st,rack,True)+lab("1 KB"),1,H),P(one(F,sq,rack,True)+lab("1 KB"),2,H),
    P(two(F,st,rack,True)+lab("2 KB"),1,H),P(two(F,sq,rack,True)+lab("2 KB"),2,H)]
OUT['kb-front-squat']=fs
OUT['squat-clean-kb']=[P(hike(F,1,2)+lab("1 KB"),1,H),P(goblet(F,st)+lab("1 KB"),2,H),P(goblet(F,sq)+lab("1 KB"),3,H),
                       P(hike(F,2)+lab("2 KB"),1,H),P(two(F,st,rack,True)+lab("2 KB"),2,H),P(two(F,sq,rack,True)+lab("2 KB"),3,H)]
# ---- racked lunge
ln=legs_lunge(F)
OUT['kb-racked-lunge']=[P(one(F,st,rack,True)+lab("1 KB"),1,H),P(one(F,ln,rack,True)+lab("1 KB"),2,H),
                        P(two(F,st,rack,True)+lab("2 KB"),1,H),P(two(F,ln,rack,True)+lab("2 KB"),2,H)]

# ---- tall sets (overhead)
F=190; H=200; LH[0]=200
st=legs_stand(F); dp=legs_dip(F); dp2=legs_dip(F,14)
up=arrow("M140 110 L140 60",dashed=False)
OUT['kb-press']=[P(one(F,st,rack,True)+lab("1 KB"),1,H),P(one(F,st,oh)+lab("1 KB"),2,H),
                 P(two(F,st,rack,True)+lab("2 KB"),1,H),P(two(F,st,oh)+lab("2 KB"),2,H)]
OUT['kb-push-press']=[P(one(F,st,rack,True)+lab("1 KB"),1,H),P(one(F,dp,rack,True)+lab("1 KB"),2,H),P(one(F,st,oh)+lab("1 KB"),3,H),
                      P(two(F,st,rack,True)+lab("2 KB"),1,H),P(two(F,dp,rack,True)+lab("2 KB"),2,H),P(two(F,st,oh)+lab("2 KB"),3,H)]
def jerk_set(n,k):
    f=one if n==1 else two; L=lab(f"{n} KB")
    return [P(f(F,st,rack,True)+L,k,H),P(f(F,dp,rack,True)+L,k+1,H),P(bump_fig(F,n)+L,k+2,H),P(f(F,dp2,oh)+L,k+3,H),P(f(F,st,oh)+L,k+4,H)]
OUT['kb-jerk']=jerk_set(1,1)+[PAD]+jerk_set(2,1)
def lc_set(n):
    L=lab(f"{n} KB")
    return [P(hike(F,n,1 if n==1 else 2)+L,1,H),P(pull_fig(F,n)+L,2,H)]+[ (lambda p,k: P(p+L,k,H)) (x,k) for x,k in []]+[]
def lc(n):
    f=one if n==1 else two; L=lab(f"{n} KB")
    j=jerk_set(n,3)
    return [P(hike(F,n,1)+L,1,H),P(pull_fig(F,n)+L,2,H)]+j+[retp("7 → 3 → 1",H)]
OUT['long-cycle']=lc(1)+[PAD]+lc(2)
OUT['kb-overhead-carry']=[P(one(F,st,oh)+lab("1 KB"),None,H),P(two(F,st,oh)+lab("2 KB"),None,H)]
F=150; H=160; LH[0]=160; st=legs_stand(F)
OUT['kb-suitcase-carry']=[P(one(F,st,suitcase),None,H)]
OUT['kb-rack-carry']=[P(one(F,st,rack,True)+lab("1 KB"),None,H),P(two(F,st,rack,True)+lab("2 KB"),None,H)]
F=190; H=200; LH[0]=200; st=legs_stand(F)

# ---- gorilla row (front): wide stance, bells between feet
F=150; H=160; LH[0]=160
def gorilla(row=False):
    lg,h=legs_hinge(F,27); sy=h-20
    R=((cx-12,sy+24),(cx-7,F-16)); bR=(cx-7,F-6)
    Lf=((cx+12,sy+24),(cx+7,F-16)); bL=(cx+7,F-6)
    if row: R=((cx-27,sy-4),(cx-15,sy+16)); bR=(cx-15,sy+27)
    out=[]; kR,aR,kL,aL=lg
    out.append(seg([(cx-8,h),kR,aR,(aR[0]-7,aR[1])],NEAR,7.5,True)); out.append(seg([(cx+8,h),kL,aL,(aL[0]+7,aL[1])],NEAR,7.5,True))
    out.append(tor(cx,sy,h))
    out.append(kb(R[1],bR)); out.append(kb(Lf[1],bL))
    out.append(seg([(cx-14,sy),R[0],R[1]],NEAR,7,True)); out.append(seg([(cx+14,sy),Lf[0],Lf[1]],NEAR,7,True))
    out.append(head((cx,sy-4)))
    if row: out.append(arrow("M34 110 L34 80",dashed=False))
    return "".join(out)
OUT['gorilla-row']=[P(gorilla(False),1,H,10),P(gorilla(True),2,H,10)]

# ---- halo (front): bell in front, at the side of the head, behind the head
def halo(stage):
    lg,h=legs_stand(F); sy=h-44; hc=(cx,sy-15)
    out=[]
    kR=(cx-10.5,(h+F-4)/2); kL=(cx+10.5,(h+F-4)/2)
    out.append(seg([(cx-8,h),kR,(cx-13,F-4),(cx-20,F-4)],NEAR,7.5,True)); out.append(seg([(cx+8,h),kL,(cx+13,F-4),(cx+20,F-4)],NEAR,7.5,True))
    out.append(tor(cx,sy,h))
    if stage==0:   # in front of chest, bell upside down
        hands=((cx-5,sy+12),(cx+5,sy+12)); b=(cx,sy+2)
        out.append(head(hc))
        out.append(seg([(cx-14,sy),(cx-16,sy+22),hands[0]],NEAR,7,True)); out.append(seg([(cx+14,sy),(cx+16,sy+22),hands[1]],NEAR,7,True))
        out.append(kb((cx,sy+12),b))
    elif stage==1: # beside the head (his right side = viewer left)
        out.append(head(hc))
        out.append(seg([(cx-14,sy),(cx-24,sy-4),(cx-20,sy-22)],NEAR,7,True))
        out.append(seg([(cx+14,sy),(cx+8,sy+10),(cx-14,sy-20)],NEAR,7,True))
        out.append(kb((cx-18,sy-22),(cx-22,sy-31)))
    else:          # behind the head
        out.append(kb((cx,sy-16),(cx,sy-24)))
        out.append(seg([(cx-14,sy),(cx-22,sy-14),(cx-5,sy-18)],NEAR,7,True)); out.append(seg([(cx+14,sy),(cx+22,sy-14),(cx+5,sy-18)],NEAR,7,True))
        out.append(head(hc))
    return "".join(out)
ring=f'<path d="M 40 30 A 40 12 0 1 0 122 26" fill="none" stroke="{ARROW}" stroke-width="3" stroke-dasharray="5 4" marker-end="url(#ah)"/>'
OUT['halo']=[P(halo(0)+ring,1,H),P(halo(1),2,H),P(halo(2),3,H)]

# ---- Thruster (front): 1 KB held in both hands / 2 KB in the rack
F=190; H=200; LH[0]=200; st=legs_stand(F); sq=legs_squat(F)
def oh_both(F,legs):
    lg,h=legs; sy=h-44
    R=((cx-17,sy-25),(cx-6,sy-47)); Lf=((cx+17,sy-25),(cx+6,sy-47))
    return fig(F,legs,R=R,Lf=Lf,bR=(cx,sy-57),top=True)
dn=arrow("M28 100 L28 150"); up=arrow("M28 170 L28 120",dashed=False)
OUT['thruster']=[P(goblet(F,st)+lab("1 KB"),1,H),P(goblet(F,sq)+dn+lab("1 KB"),2,H),P(oh_both(F,st)+up+lab("1 KB"),3,H),
                 P(two(F,st,rack,True)+lab("2 KB"),1,H),P(two(F,sq,rack,True)+dn+lab("2 KB"),2,H),P(two(F,st,oh)+up+lab("2 KB"),3,H)]


for k,v in list(OUT.items()):
    a=[x for x in v if '>1 KB<' in x]; b2=[x for x in v if '>2 KB<' in x]
    if a and b2:
        rest=[x for x in v if x and x not in a and x not in b2]
        # panels without a label (return arrow) belong to both sets, in place
        def keep(lbl):
            out=[]
            for x in v:
                if not x: continue
                if lbl in x or (x in rest): out.append(x)
            # each set gets its own copy of the return panel at the end only once
            seen=[]; res=[]
            for x in out:
                if x in rest and x in seen: continue
                seen.append(x); res.append(x)
            return res
        OUT[k]={"1":keep('>1 KB<'),"2":keep('>2 KB<')}
open('front_b1_out.py','w').write('FRONT='+repr(OUT))
print({k:len(v) for k,v in OUT.items()})

# ---- KB snatch (front, one bell): hike, high pull, punch through, lockout
F=190; H=200; LH[0]=200; st=legs_stand(F)
def snatch_front(stage):
    lg,h=st; sy=h-44
    if stage==2: R=((cx-30,sy-4),(cx-13,sy+2)); bR=(cx-13,sy+13); top=True
    else: R=((cx-21,sy-22),(cx-17,sy-44)); bR=(cx-24,sy-38); top=False
    Lf,_=hang(+1,sy)
    return fig(F,(lg,h),R=R,bR=bR,Lf=Lf,top=top)
OUT['kb-snatch']=[P(hike(F,1,1),1,H),P(snatch_front(2)+arrow("M30 150 L30 100",dashed=False),2,H),P(snatch_front(3),3,H),P(one(F,st,oh),4,H)]
open('front_b1_out.py','w').write('FRONT='+repr(OUT))

# ---- batch 3 front views: half snatch, sumo deadlift high pull, farmer's carry
F=190; H=200; LH[0]=200; st=legs_stand(F)
OUT['half-snatch']=[P(hike(F,1,1),1,H),P(snatch_front(2),2,H),P(snatch_front(3),3,H),P(one(F,st,oh),4,H),P(one(F,st,rack,True),5,H)]
def sdhp_front(top):
    lg,h=legs_hinge(F,27) if not top else (((cx-22,(F-4-65+F-4)/2),(cx-27,F-4),(cx+22,(F-4-65+F-4)/2),(cx+27,F-4)),F-4-63)
    sy=h-(30 if not top else 44)
    if top: R=((cx-28,sy-6),(cx-5,sy+8)); Lf=((cx+28,sy-6),(cx+5,sy+8)); b=(cx,sy+18)
    else: R=((cx-10,sy+26),(cx-4,F-26)); Lf=((cx+10,sy+26),(cx+4,F-26)); b=(cx,F-16)
    return fig(F,(lg,h),R=R,Lf=Lf,bR=b,top=top,sy=sy)
OUT['sdhp']=[P(sdhp_front(False),1,H),P(sdhp_front(True),2,H)]
F=150; H=160; LH[0]=160; st=legs_stand(F)
OUT['farmer']=[P(two(F,st,suitcase),None,H)]
F=190; H=200; LH[0]=200; st=legs_stand(F); sq=legs_squat(F)
jl,jh=st; jlegs=((cx-10.5,(jh-14+F-18)/2),(cx-12,F-18),(cx+10.5,(jh-14+F-18)/2),(cx+12,F-18))
OUT['kb-jump-squat']=[P(goblet(F,sq)+arrow("M28 100 L28 150"),1,H),P(goblet(F,(jlegs,jh-14))+arrow("M28 170 L28 120",dashed=False),2,H)]
open('front_b1_out.py','w').write('FRONT='+repr(OUT))
