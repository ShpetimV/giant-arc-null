import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json, time
import numpy as np, polars as pl
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from astropy.cosmology import FlatLambdaCDM
t0=time.time()
OUT=RESULTS
Z=np.load(os.path.join(OUT,'c16_cellcounts.npz'))
cell=Z['cell']; ctree=cKDTree(cell)
TR=['desi_lrg','desi_elg','eboss_lrg']
C={t:Z[t] for t in TR}
TOT={t:C[t].sum(axis=(1,2)) for t in TR}
R_ref={t:{ps:(C[t][:,ps,1].sum()/max(C[t][:,ps,2].sum(),1)) for ps in (0,1)} for t in TR}
print('R_ref',{t:{k:round(v,4) for k,v in R_ref[t].items()} for t in TR})
def unitvec(ra,dec):
    ra=np.radians(ra);dec=np.radians(dec)
    return np.stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)],axis=-1)
def radec(u):
    return np.degrees(np.arctan2(u[...,1],u[...,0]))%360, np.degrees(np.arcsin(np.clip(u[...,2],-1,1)))
# ---- footprints ----
cos=FlatLambdaCDM(H0=70,Om0=0.27); DC=cos.comoving_distance(0.802).value
print('D_C(0.802)=',round(DC,1),'Mpc; 1 deg =',round(DC*np.pi/180,1),'Mpc')
# band: grid of 0.75 deg discs
bc=[]
for dec in np.arange(33.5,44.0,1.0):
    step=1.0/np.cos(np.radians(dec))
    for ra in np.arange(200+step/2,232,step): bc.append((ra,dec))
bc=np.array(bc); band={'u':unitvec(bc[:,0],bc[:,1]),'r':np.full(len(bc),0.75)}
# tube: quadratic spine through digitised blobs
pts=np.array([(-461,103),(-514,39),(-472,18),(-414,39),(-371,50),(-350,18),(-297,18),(-255,2),(-202,-3),(-106,2),(-64,-19),(-117,-61),(-27,50),(32,2),(69,60),(106,23),(159,60),(217,39),(228,119),(275,108),(312,76),(355,124),(376,166)],float)
cq=np.polyfit(pts[:,0],pts[:,1],2)
xs=np.arange(-530,390+1,25.0); ys=np.polyval(cq,xs)
a0,d0=np.radians(215.405),np.radians(38.361)
xi=xs/DC; eta=ys/DC
den=np.cos(d0)-eta*np.sin(d0)
ra=np.degrees(a0+np.arctan2(xi,den))%360
dec=np.degrees(np.arctan2((np.sin(d0)+eta*np.cos(d0))*np.cos(np.arctan2(xi,den)),den))
tube={'u':unitvec(ra,dec),'r':np.full(len(xs),np.degrees(75/DC))}
print('spine coeffs',cq.tolist(),' tube RA',round(ra.min(),2),round(ra.max(),2),' Dec',round(dec.min(),2),round(dec.max(),2),' r_deg',round(np.degrees(75/DC),3), 'n discs',len(xs))
json.dump({'band_centres':bc.tolist(),'tube_ra':ra.tolist(),'tube_dec':dec.tolist(),'tube_r_deg':float(np.degrees(75/DC)),'spine_coeffs':cq.tolist(),'DC':DC},open(os.path.join(OUT,'c16_footprints.json'),'w'))
# ---- expected density per tracer (median over random 1-deg discs with N>0 in NGC box) ----
rng=np.random.default_rng(16016)
ru=rng.normal(size=(40000,3)); ru/=np.linalg.norm(ru,axis=1)[:,None]
rra,rdec=radec(ru); m=(rra>100)&(rra<270)&(rdec>-10)&(rdec<80); ru=ru[m][:8000]
rc=2*np.sin(np.radians(1.0)/2)
lists=ctree.query_ball_point(ru,rc,workers=-1)
dens={}
for t in TR:
    n=np.array([TOT[t][l].sum() for l in lists]); nc=np.array([len(l) for l in lists])
    ok=n>0; dens[t]=float(np.median(n[ok]/nc[ok]))
print('median density per cell',dens)
def evaluate(fp_u,fp_r,need_slice=True):
    rc=2*np.sin(np.radians(fp_r)/2)
    L=[np.asarray(ctree.query_ball_point(fp_u[k],rc[k]),dtype=np.int64) for k in range(len(fp_u))]
    out={}
    for t in TR:
        nall=np.array([TOT[t][l].sum() for l in L]); exp=np.array([dens[t]*len(l) for l in L])
        cov=nall>=0.3*exp
        f=cov.mean()
        if cov.sum()==0: out[t]=dict(cov=0.,ncell=0,d=np.nan,nsl=0,exp=0.); continue
        cells=np.unique(np.concatenate([L[k] for k in np.where(cov)[0]]))
        A=C[t][cells].sum(axis=0)  # [ps][code]
        nsl=A[:,1].sum(); expv=sum(A[ps,2]*R_ref[t][ps] for ps in (0,1))
        out[t]=dict(cov=float(f),ncell=int(len(cells)),nsl=int(nsl),exp=float(expv),d=(float(nsl/expv-1) if (need_slice and expv>0) else np.nan))
    return out
# GA footprint coverage only (no slice statistic computed here)
ga_cov={}
for name,fp in [('band',band),('tube',tube)]:
    o=evaluate(fp['u'],fp['r'],need_slice=False)
    ga_cov[name]={t:{'cov':o[t]['cov'],'ncell':o[t]['ncell']} for t in TR}
print('GA footprint coverage (no slice counts):',json.dumps(ga_cov))
# ---- rotation null ----
rows=[]
for name,fp in [('band',band),('tube',tube)]:
    U=fp['u']; r=fp['r']; cen=U.mean(axis=0); cen/=np.linalg.norm(cen)
    maxr=np.degrees(np.arccos(np.clip(U@cen,-1,1))).max()+r.max()
    rots=Rotation.random(400000,random_state=16016 if name=='band' else 16017)
    cr=rots.apply(cen); cra,cdec=radec(cr)
    pre=np.where((cra>105)&(cra<265)&(cdec>-5)&(cdec<75))[0]
    nacc=0
    for k in pre:
        Ur=rots[int(k)].apply(U)
        # blindness: rotated footprint must not overlap the GA footprint (+3 deg margin)
        sep=np.degrees(np.arccos(np.clip((Ur@cen),-1,1))).min()
        if sep< maxr+3: continue
        o=evaluate(Ur,r)
        rec={'footprint':name,'rot':int(k)}
        for t in TR: rec.update({f'{t}_cov':o[t]['cov'],f'{t}_d':o[t]['d'],f'{t}_nsl':o[t]['nsl'],f'{t}_exp':o[t]['exp'],f'{t}_ncell':o[t]['ncell']})
        rows.append(rec); nacc+=1
        if nacc>=2500 or time.time()-t0>1500: break
    print(name,'accepted rotations',nacc, round(time.time()-t0,1),'s')
df=pl.DataFrame(rows)
df.write_parquet(os.path.join(OUT,'c16_null_rotations.parquet'))
summ={'R_ref':R_ref,'density_per_cell':dens,'ga_coverage':ga_cov}
for name in ['band','tube']:
    for t in TR:
        s=df.filter((pl.col('footprint')==name))
        for lo in [0.5,0.8]:
            ss=s.filter(pl.col(f'{t}_cov')>=lo)[f'{t}_d'].drop_nans().to_numpy()
            if len(ss)<20: continue
            pois=np.median(np.sqrt(1/np.maximum(s.filter(pl.col(f'{t}_cov')>=lo)[f'{t}_nsl'].to_numpy(),1)+1/np.maximum(s.filter(pl.col(f'{t}_cov')>=lo)[f'{t}_exp'].to_numpy(),1)))
            summ[f'{name}_{t}_cov{lo}']={'n':int(len(ss)),'mean':float(ss.mean()),'sd':float(ss.std(ddof=1)),'p2.5':float(np.percentile(ss,2.5)),'p97.5':float(np.percentile(ss,97.5)),'poisson_sd_median':float(pois)}
            print(name,t,lo,summ[f'{name}_{t}_cov{lo}'])
json.dump(summ,open(os.path.join(OUT,'c16_null_summary.json'),'w'),indent=1,default=float)
print('done',round(time.time()-t0,1),'s')
