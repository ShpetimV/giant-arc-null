import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import re, os, requests, html
OUT=FIGS
os.makedirs(OUT,exist_ok=True)
url='https://ar5iv.labs.arxiv.org/html/2201.06875'
r=requests.get(url,timeout=120); print(r.status_code,len(r.text))
t=r.text
# figures with captions
figs=re.findall(r'<figure[^>]*>(.*?)</figure>',t,flags=re.S)
print('n figures',len(figs))
for i,f in enumerate(figs[:20]):
    imgs=re.findall(r'<img[^>]+src="([^"]+)"',f)
    cap=re.sub('<[^>]+>','',' '.join(re.findall(r'<figcaption[^>]*>(.*?)</figcaption>',f,flags=re.S)))
    cap=html.unescape(re.sub(r'\s+',' ',cap))[:300]
    print(i,imgs[:3],'|',cap)
# sentences mentioning RA / Dec / degrees / centre
for m in re.finditer(r'([^.]{0,200}(RA|Dec|declination|right ascension|deg|°)[^.]{0,200}\.)',re.sub('<[^>]+>','',t)):
    s=html.unescape(re.sub(r'\s+',' ',m.group(1)))
    if any(k in s for k in ['RA','Dec','centre','center','field']): print('>>',s[:400])
