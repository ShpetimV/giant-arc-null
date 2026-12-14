import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import re, os, requests
OUT=FIGS
t=requests.get('https://ar5iv.labs.arxiv.org/html/2201.06875',timeout=120).text
imgs=re.findall(r'<img[^>]+src="([^"]+)"',t)
print(len(imgs)); print(imgs[:40])
for s in imgs[:12]:
    if not s.endswith('.png'): continue
    u='https://ar5iv.labs.arxiv.org'+s if s.startswith('/') else s
    fn=os.path.join(OUT,os.path.basename(s))
    if not os.path.exists(fn):
        rr=requests.get(u,timeout=120)
        open(fn,'wb').write(rr.content)
    print(fn,os.path.getsize(fn))
