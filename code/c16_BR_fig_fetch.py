import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, requests
OUT=FIGS
for nm in ['topcat_visually_identified.png','Rplot_abs_flat_SN_4_2_4.png','topcat_filfinder_identified.png']:
    u='https://arxiv.org/html/2402.07591v2/'+nm
    fn=os.path.join(OUT,'BR_'+nm)
    r=requests.get(u,timeout=120); print(nm,r.status_code,len(r.content))
    if r.status_code==200: open(fn,'wb').write(r.content)
