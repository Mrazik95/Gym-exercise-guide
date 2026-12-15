# Puts the drawing data (FIGS / FIGS_FRONT) into the app's index.html, minified.
# Usage: python3 inject.py [path/to/index.html]   (default: the app two folders up)
import json,re,sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
from fig import DEFS
def mini(svg):
    if not svg: return svg
    svg=svg.replace(DEFS,'').replace(' xmlns="http://www.w3.org/2000/svg"','').replace(' role="img"','')
    svg=svg.replace(' stroke-linecap="round"','').replace(' stroke-linejoin="round"','')
    svg=re.sub(r'(\d+\.\d)\d+',r'\1',svg)
    svg=re.sub(r'\.0(?=[^\d])','',svg)
    return svg.replace('"',"'")
def m(v): return {k:[mini(x) for x in vv] for k,vv in v.items()} if isinstance(v,dict) else [mini(x) for x in v]
G={}
exec(open(os.path.join(HERE,'poses_out.py')).read(),G); A=dict(G['OUT'])
exec(open(os.path.join(HERE,'batch1_out.py')).read(),G); A.update(G['OUT'])
exec(open(os.path.join(HERE,'batch2_out.py')).read(),G); A.update(G['OUT'])
exec(open(os.path.join(HERE,'batch3_out.py')).read(),G); A.update(G['OUT'])
exec(open(os.path.join(HERE,'batch4_out.py')).read(),G); A.update(G['OUT'])
exec(open(os.path.join(HERE,'batch5_out.py')).read(),G); A.update(G['OUT'])
exec(open(os.path.join(HERE,'batch6_out.py')).read(),G); A.update(G['OUT'])
exec(open(os.path.join(HERE,'batch7_out.py')).read(),G); A.update(G['OUT'])
exec(open(os.path.join(HERE,'front_b1_out.py')).read(),G); FR=dict(G['FRONT'])
exec(open(os.path.join(HERE,'batch6_front_out.py')).read(),G); FR.update(G['FRONT'])
A={k:m(v) for k,v in A.items()}; FR={k:m(v) for k,v in FR.items()}
p=sys.argv[1] if len(sys.argv)>1 else os.path.join(HERE,'..','..','index.html')
s=open(p).read()
i=s.find('const FIGS='); j=s.find('function openDetail(kind,item,push=true){')
s=s[:i]+('const FIGS='+json.dumps(A,ensure_ascii=False,separators=(',',':'))+';\nconst FIGS_FRONT='+json.dumps(FR,ensure_ascii=False,separators=(',',':'))+
 ';\nlet figView=store.get("gg-view","side");\nlet figKB=store.get("gg-kb","1");\n')+s[j:]
# one shared copy of the arrowhead definitions + default round line ends
shared='<svg id="figdefs" width="0" height="0" style="position:absolute" aria-hidden="true">'+DEFS+'</svg>'
if 'id="figdefs"' not in s:
    s=s.replace('<body>','<body>\n'+shared,1)
if '.figs svg path,' not in s:
    s=s.replace('  .figs svg{width:100%;height:auto;display:block}','  .figs svg{width:100%;height:auto;display:block}\n  .figs svg path,.figs svg line{stroke-linecap:round;stroke-linejoin:round}',1)
open(p,'w').write(s)
print('html KB',len(s.encode())//1024,'figs KB',(len(json.dumps(A))+len(json.dumps(FR)))//1024)
