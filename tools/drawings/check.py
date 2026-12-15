import re,sys
from playwright.sync_api import sync_playwright
# Opens every exercise and glossary term in both languages and views. Needs the app
# served at http://localhost:8765 (e.g. run 'python3 -m http.server 8765' in the app folder)
# and Playwright (pip install playwright; playwright install chromium).
import os
HERE=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(HERE,'..','..','index.html')).read()
ids=re.findall(r'\{id:"([a-z0-9-]+)",cat:',s)
abbrs=re.findall(r'\{abbr:"([^"]+)",cat:',s)
terms=['t-'+re.sub(r'^-|-$','',re.sub(r'[^a-z0-9]+','-',a.lower())) for a in abbrs]
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844}); errs=[]
    pg.on('pageerror',lambda e: errs.append(str(e)))
    for lang in ['en','cs']:
        for v,kb in [('side','1'),('front','2')]:
            pg.goto('http://localhost:8765/index.html'); pg.click(f'button[data-lang="{lang}"]')
            pg.evaluate(f"localStorage.setItem('gg-view',JSON.stringify('{v}'));localStorage.setItem('gg-kb',JSON.stringify('{kb}'))")
            for h in ids+(terms if v=='side' else []):
                pg.goto(f'http://localhost:8765/index.html#{h}'); pg.reload()
                if not pg.locator('#detail.open').count(): errs.append(h)
    pg.evaluate("localStorage.clear()"); b.close()
print(len(ids),'exercises',len(terms),'terms; errors',len(errs),errs[:3])
sys.exit(1 if errs or len(ids)<71 else 0)
