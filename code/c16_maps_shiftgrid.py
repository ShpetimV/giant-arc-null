import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json, time
import numpy as np, polars as pl
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from scipy.ndimage import gaussian_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
t0=time.time()
OUT=RESULTS
FP=json.load(open(os.path.join(OUT,'c16_footprints.json'))); DC=FP['DC']; cq=np.array(FP['spine_coeffs'])
a0,d0=np.radians(215.405),np.radians(38.361)
def tp(ra,dec):
    a=np.radians(ra);d=np.radians(dec)
    cc=np.sin(d0)*np.sin(d)+np.cos(d0)*np.cos(d)*np.cos(a-a0)
    xi=np.cos(d)*np.sin(a-a0)/cc; eta=(np.cos(d0)*np.sin(d)-np.sin(d0)*np.cos(d)*np.cos(a-a0))/cc
    return xi*DC,eta*DC,cc
def inv(x,y):
    xi=x/DC;eta=y/DC;den=np.cos(d0)-eta*np.sin(d0)
    ra=np.degrees(a0+np.arctan2(xi,den))%360
    dec=np.degrees(np.arctan2((np.sin(d0)+eta*np.cos(d0))*np.cos(np.arctan2(xi,den)),den)); return ra,dec
def unitvec(ra,dec):
    ra=np.radians(ra);dec=np.radians(dec)
    return np.stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)],axis=-1)
# ---------- maps ----------
ab=pl.read_parquet(os.path.join(DATA,'anand21_mgii.parquet'))
cl=299792.458
ab=ab.filter((pl.col('Z_ABS')>0.3)).with_columns((cl*((1+pl.col('Z_QSO'))**2-(1+pl.col('Z_ABS'))**2)/((1+pl.col('Z_QSO'))**2+(1+pl.col('Z_ABS'))**2)).alias('vsep')).filter(pl.col('vsep')>5000).unique(subset=['PARENT_QSO_ID','Z_ABS'])
sl=ab.filter(pl.col('Z_ABS').is_between(0.742,0.862))
x,y,cc=tp(sl['RA_QSO'].to_numpy(),sl['DEC_QSO'].to_numpy()); m=(cc>0)&(x>-720)&(x<590)&(y>-520)&(y<610)
xa,ya=x[m],y[m]; print('Anand21 slice absorbers in Lopez Fig1 field:',m.sum())
T=pl.read_parquet(os.path.join(OUT,'c16_tracers_ngc.parquet')).filter(pl.col('tracer')=='desi_lrg')
gx,gy,gc=tp(T['target_ra'].to_numpy(),T['target_dec'].to_numpy()); z=T['z'].to_numpy()
g=(gc>0)&(gx>-720)&(gx<590)&(gy>-520)&(gy<610)
ins=g&(z>=0.742)&(z<=0.862); side=g&(((z>=0.62)&(z<=0.70))|((z>=0.90)&(z<=0.98)))
bins=[np.arange(-720,591,10),np.arange(-520,611,10)]
Hs,_,_=np.histogram2d(gx[ins],gy[ins],bins=bins); Hb,_,_=np.histogram2d(gx[side],gy[side],bins=bins)
Rref=1.0282  # DESI LRG photsys N reference ratio
s=4.0  # 40 Mpc smoothing
Ss=gaussian_filter(Hs,s); Sb=gaussian_filter(Hb,s)
dmap=np.where(Sb>0.5*np.median(Sb[Sb>0]),Ss/(Sb*Rref)-1,np.nan)
Ha,_,_=np.histogram2d(xa,ya,bins=bins); Sa=gaussian_filter(Ha,1.1)
xs=np.linspace(-530,390,100); ys=np.polyval(cq,xs)
fig,ax=plt.subplots(1,2,figsize=(15,6.2))
ax[0].imshow(Sa.T,origin='lower',extent=[-720,590,-520,610],cmap='Greys',aspect='equal')
ax[0].plot(xa,ya,'.',ms=1.5,color='tab:blue',alpha=0.5)
ax[0].set_title(f'Anand+21 Mg II absorbers, z=0.742-0.862 (N={m.sum()}), 11 Mpc smoothing\nsame tangent plane as Lopez+22 Fig.1 (east right)')
im=ax[1].imshow(dmap.T,origin='lower',extent=[-720,590,-520,610],cmap='RdBu_r',vmin=-0.4,vmax=0.4,aspect='equal')
ax[1].set_title('DESI DR1 LRG slice overdensity (side-band normalised), 40 Mpc smoothing')
plt.colorbar(im,ax=ax[1],fraction=0.04)
for a in ax:
    a.plot(xs,ys,'r-',lw=1); a.plot(xs,ys+75,'r--',lw=0.8); a.plot(xs,ys-75,'r--',lw=0.8)
    # band outline
    for (r1,r2,d1,d2) in [(200,232,33,44)]:
        rr=np.r_[np.linspace(r1,r2,50),np.full(50,r2),np.linspace(r2,r1,50),np.full(50,r1)]
        dd=np.r_[np.full(50,d1),np.linspace(d1,d2,50),np.full(50,d2),np.linspace(d2,d1,50)]
        bx,by,_=tp(rr,dd); a.plot(bx,by,'k:',lw=1)
    a.set_xlabel('Mpc (east to right)'); a.set_ylabel('Mpc (north up)'); a.set_xlim(-720,590); a.set_ylim(-520,610)
plt.tight_layout(); fp=os.path.join(OUT,'c16_fig_GA_maps.png'); plt.savefig(fp,dpi=110); plt.close()
print('figure',fp, round(time.time()-t0,1),'s')
# ---------- shifted-tube grid with max-statistic null (DESI LRG, eBOSS LRG; main config) ----------
Z=np.load(os.path.join(OUT,'c16_cellcounts.npz')); cell=Z['cell']; ctree=cKDTree(cell)
dens=json.load(open(os.path.join(OUT,'c16_null_summary.json')))['density_per_cell']
C={t:Z[t] for t in ['desi_lrg','eboss_lrg']}; TOT={t:C[t].sum(axis=(1,2)) for t in C}
R_ref={t:[C[t][:,ps,1].sum()/max(C[t][:,ps,2].sum(),1) for ps in (0,1)] for t in C}
r_deg=FP['tube_r_deg']; xs0=np.arange(-530,391,25.0)
shifts=[(dx,dy) for dx in (-150,-75,0,75,150) for dy in (-150,-75,0,75,150)]
TUBES=[]
for dx,dy in shifts:
    ra,dec=inv(xs0+dx,np.polyval(cq,xs0)+dy); TUBES.append(unitvec(ra,dec))
def dval(U,t):
    rc=2*np.sin(np.radians(r_deg)/2)
    L=ctree.query_ball_point(U,rc)
    L=[np.asarray(l,dtype=np.int64) for l in L]
    nall=np.array([TOT[t][l].sum() for l in L]); exp=np.array([dens[t]*len(l) for l in L]); cov=nall>=0.3*exp
    if cov.mean()<0.8: return np.nan
    cells=np.unique(np.concatenate([L[k] for k in np.where(cov)[0]])); A=C[t][cells].sum(axis=0)
    return A[:,1].sum()/sum(A[ps,2]*R_ref[t][ps] for ps in (0,1))-1
res={}
nullfull=pl.read_parquet(os.path.join(OUT,'c16_null_full_tube.parquet'))
rots=Rotation.random(400000,random_state=16017)
ks=pl.read_parquet(os.path.join(OUT,'c16_null_rotations.parquet')).filter(pl.col('footprint')=='tube')['rot'].to_list()
for t in ['desi_lrg','eboss_lrg']:
    ga=np.array([dval(U,t) for U in TUBES])
    nm=[]
    for k in ks[:600]:
        R=rots[k]; vals=np.array([dval(R.apply(U),t) for U in TUBES])
        if np.isfinite(vals).sum()>=20: nm.append(np.nanmax(vals))
    nm=np.array(nm)
    res[t]={'GA_shift_grid':ga.tolist(),'GA_max':float(np.nanmax(ga)),'GA_min':float(np.nanmin(ga)),'null_max_mean':float(nm.mean()),'null_max_sd':float(nm.std()),'p_max':float((np.sum(nm>=np.nanmax(ga))+1)/(len(nm)+1)),'n_null':int(len(nm))}
    print(t,{k:(round(v,4) if isinstance(v,float) else v) for k,v in res[t].items() if k!='GA_shift_grid'})
    print('  grid (dy rows -150..150, dx cols -150..150):'); print(np.round(ga.reshape(5,5).T,3))
# ---------- injection sanity check (DESI LRG, tube): duplicate 30% of slice galaxies inside tube cells ----------
t='desi_lrg'; U=TUBES[12]; rc=2*np.sin(np.radians(r_deg)/2)
cells=np.unique(np.concatenate([np.asarray(l,dtype=np.int64) for l in ctree.query_ball_point(U,rc)]))
A=C[t][cells].sum(axis=0).astype(float); d0v=A[:,1].sum()/sum(A[ps,2]*R_ref[t][ps] for ps in (0,1))-1
rng=np.random.default_rng(5); inj=rng.binomial(A[:,1].astype(int),0.30)
A2=A.copy(); A2[:,1]+=inj; d1v=A2[:,1].sum()/sum(A2[ps,2]*R_ref[t][ps] for ps in (0,1))-1
res['injection']={'d_before':float(d0v),'d_after_30pct':float(d1v),'expected_after':float((1+d0v)*1.3-1)}
print('injection',res['injection'])
json.dump(res,open(os.path.join(OUT,'c16_shift_grid_injection.json'),'w'),indent=1)
print('done',round(time.time()-t0,1),'s')
