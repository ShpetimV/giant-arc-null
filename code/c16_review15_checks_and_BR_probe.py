import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json, re, time, requests
import numpy as np, polars as pl
from scipy.spatial import cKDTree
t0=time.time()
OUT=RESULTS
Z=np.load(os.path.join(OUT,'c16_cellcounts.npz')); cell=Z['cell']; ctree=cKDTree(cell)
FP=json.load(open(os.path.join(OUT,'c16_footprints.json'))); DC=FP['DC']
dens=json.load(open(os.path.join(OUT,'c16_null_summary.json')))['density_per_cell']
TR=['desi_lrg','desi_elg','eboss_lrg']; C={t:Z[t] for t in TR}; TOT={t:C[t].sum(axis=(1,2)) for t in TR}
R_ref={t:[C[t][:,ps,1].sum()/max(C[t][:,ps,2].sum(),1) for ps in (0,1)] for t in TR}
def unitvec(ra,dec):
    ra=np.radians(ra);dec=np.radians(dec)
    return np.stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)],axis=-1)
a0,d0=np.radians(215.405),np.radians(38.361)
def inv(x,y):
    xi=x/DC;eta=y/DC;den=np.cos(d0)-eta*np.sin(d0)
    ra=np.degrees(a0+np.arctan2(xi,den))%360
    dec=np.degrees(np.arctan2((np.sin(d0)+eta*np.cos(d0))*np.cos(np.arctan2(xi,den)),den)); return ra,dec
# (a) central-disc descriptive check: 100 Mpc discs at SZ cluster and arc midpoint, null = random disc positions in NGC
rdeg=np.degrees(100/DC); rc=2*np.sin(np.radians(rdeg)/2)
def disc_d(u,t):
    cells=np.asarray(ctree.query_ball_point(u,rc),dtype=np.int64)
    nall=TOT[t][cells].sum(); 
    if nall<0.3*dens[t]*len(cells): return np.nan
    A=C[t][cells].sum(axis=0); return A[:,1].sum()/sum(A[ps,2]*R_ref[t][ps] for ps in (0,1))-1
rng=np.random.default_rng(99); ru=rng.normal(size=(60000,3)); ru/=np.linalg.norm(ru,axis=1)[:,None]
rra=np.degrees(np.arctan2(ru[:,1],ru[:,0]))%360; rdec=np.degrees(np.arcsin(ru[:,2]))
ga_u=unitvec(np.array([215.405]),np.array([38.361]))[0]
far=(ru@ga_u)<np.cos(np.radians(25))
ru=ru[(rra>105)&(rra<265)&(rdec>-5)&(rdec<75)&far][:6000]
out={}
for nm,(x,y) in {'SZ_cluster':(0,0),'arc_midpoint':(-70,10)}.items():
    ra,dec=inv(np.array([x]),np.array([y])); u=unitvec(ra,dec)[0]
    for t in ['desi_lrg','eboss_lrg']:
        v=np.array([disc_d(uu,t) for uu in ru]); v=v[np.isfinite(v)]
        o=disc_d(u,t); out[f'{nm}|{t}']={'delta':float(o),'null_mean':float(v.mean()),'null_sd':float(v.std()),'z':float((o-v.mean())/v.std()),'n_null':int(len(v))}
        print(nm,t,{k:round(vv,3) if isinstance(vv,float) else vv for k,vv in out[f'{nm}|{t}'].items()})
# (b) shift grid evaluable counts
sg=json.load(open(os.path.join(OUT,'c16_shift_grid_injection.json')))
for t in ['desi_lrg','eboss_lrg']:
    g=np.array(sg[t]['GA_shift_grid'],dtype=float); out[f'shiftgrid_evaluable|{t}']=int(np.isfinite(g).sum()); print('shift grid evaluable',t,int(np.isfinite(g).sum()),'of 25')
# (c) point-sampled band coverage area for DESI LRG (cells inside the RA/Dec box with any LRG at 0.4<z<1.1 in a 0.5 deg neighbourhood)
cra=np.degrees(np.arctan2(cell[:,1],cell[:,0]))%360; cdec=np.degrees(np.arcsin(cell[:,2]))
box=(cra>=200)&(cra<=232)&(cdec>=33)&(cdec<=44)
bc=np.where(box)[0]; cell_deg2=41252.96/len(cell)
nb=ctree.query_ball_point(cell[bc],2*np.sin(np.radians(0.5)/2))
for t in ['desi_lrg','eboss_lrg']:
    covd=np.array([TOT[t][np.asarray(l)].sum()>=0.3*dens[t]*len(l) for l in nb])
    out[f'box_area|{t}']={'box_deg2':float(len(bc)*cell_deg2),'covered_deg2':float(covd.sum()*cell_deg2)}
    print('box area',t,out[f'box_area|{t}'])
json.dump(out,open(os.path.join(OUT,'c16_review15_checks.json'),'w'),indent=1)
# BR paper figures
r=requests.get('https://arxiv.org/html/2402.07591',timeout=120); print('BR html',r.status_code,len(r.text))
t=r.text
figs=re.findall(r'<figure[^>]*>(.*?)</figure>',t,flags=re.S)
import html as H
for i,f in enumerate(figs[:40]):
    imgs=re.findall(r'<img[^>]+src="([^"]+)"',f)
    cap=H.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>','',' '.join(re.findall(r'<figcaption[^>]*>(.*?)</figcaption>',f,flags=re.S)))))[:220]
    if imgs: print(i,imgs[:2],'|',cap)
print(round(time.time()-t0,1),'s')
