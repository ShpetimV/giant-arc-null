import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json, time
import numpy as np, polars as pl
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
t0=time.time()
OUT=RESULTS
Z=np.load(os.path.join(OUT,'c16_cellcounts.npz')); cell=Z['cell']; ctree=cKDTree(cell); NC=len(cell)
T=pl.read_parquet(os.path.join(OUT,'c16_tracers_ngc.parquet'))
TR=['desi_lrg','desi_elg','eboss_lrg']; BIAS={'desi_lrg':2.0,'desi_elg':1.3,'eboss_lrg':2.3}
def unitvec(ra,dec):
    ra=np.radians(ra);dec=np.radians(dec)
    return np.stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)],axis=-1)
CONF={'main':((0.742,0.862),((0.62,0.70),(0.90,0.98))),
      'altside':((0.742,0.862),((0.66,0.72),(0.88,0.94))),
      'off_lo':((0.50,0.60),((0.42,0.48),(0.62,0.68))),
      'off_hi':((0.95,1.05),((0.90,0.93),(1.07,1.10)))}
def cube(ra,dec,z,ps,conf):
    sl,sb=CONF[conf]
    u=unitvec(ra,dec); _,ci=ctree.query(u,workers=-1)
    code=np.zeros(len(z),dtype=np.int64)
    code[(z>=sl[0])&(z<=sl[1])]=1
    for a,b in sb: code[(z>=a)&(z<=b)]=2
    arr=np.zeros((NC,2,3),dtype=np.int32); np.add.at(arr,(ci,ps,code),1); return arr
CUBE={}
for t in TR:
    s=T.filter(pl.col('tracer')==t)
    ra,dec,z=s['target_ra'].to_numpy(),s['target_dec'].to_numpy(),s['z'].to_numpy(); ps=(s['photsys'].to_numpy()=='N').astype(np.int64)
    for c in CONF: CUBE[(t,c)]=cube(ra,dec,z,ps,c)
# absorbers (Anand21 after cuts), main configuration only
ab=pl.read_parquet(os.path.join(DATA,'anand21_mgii.parquet'))
cl=299792.458
ab=ab.filter((pl.col('Z_ABS')>0.3)&(pl.col('REST_EW_MGII_2796')>0)).with_columns((cl*((1+pl.col('Z_QSO'))**2-(1+pl.col('Z_ABS'))**2)/((1+pl.col('Z_QSO'))**2+(1+pl.col('Z_ABS'))**2)).alias('vsep')).filter(pl.col('vsep')>5000).unique(subset=['PARENT_QSO_ID','Z_ABS'])
ABC=cube(ab['RA_QSO'].to_numpy(),ab['DEC_QSO'].to_numpy(),ab['Z_ABS'].to_numpy(),np.zeros(ab.height,dtype=np.int64),'main')[:,0,:]
ngc=np.zeros(NC,bool); cra=np.degrees(np.arctan2(cell[:,1],cell[:,0]))%360; ngc=(cra>100)&(cra<270)
R_abs=ABC[ngc,1].sum()/ABC[ngc,2].sum()
TOT={t:CUBE[(t,'main')].sum(axis=(1,2)) for t in TR}
R_ref={(t,c):[CUBE[(t,c)][:,ps,1].sum()/max(CUBE[(t,c)][:,ps,2].sum(),1) for ps in (0,1)] for t in TR for c in CONF}
dens=json.load(open(os.path.join(OUT,'c16_null_summary.json')))['density_per_cell']
FP=json.load(open(os.path.join(OUT,'c16_footprints.json')))
bc=np.array(FP['band_centres'])
FOOT={'band':(unitvec(bc[:,0],bc[:,1]),np.full(len(bc),0.75)),
      'tube':(unitvec(np.array(FP['tube_ra']),np.array(FP['tube_dec'])),np.full(len(FP['tube_ra']),FP['tube_r_deg']))}
def evaluate(U,r):
    rc=2*np.sin(np.radians(r)/2)
    L=[np.asarray(ctree.query_ball_point(U[k],rc[k]),dtype=np.int64) for k in range(len(U))]
    allcells=np.unique(np.concatenate(L))
    a=ABC[allcells].sum(axis=0); dab=a[1]/(a[2]*R_abs)-1 if a[2]>0 else np.nan
    out={'d_abs':float(dab),'n_abs_slice':int(a[1])}
    for t in TR:
        nall=np.array([TOT[t][l].sum() for l in L]); exp=np.array([dens[t]*len(l) for l in L]); cov=nall>=0.3*exp
        out[f'{t}_cov']=float(cov.mean())
        if cov.sum()==0: continue
        cells=np.unique(np.concatenate([L[k] for k in np.where(cov)[0]]))
        out[f'{t}_fracN']=float(CUBE[(t,'main')][cells,1,:].sum()/max(CUBE[(t,'main')][cells].sum(),1))
        for c in CONF:
            A=CUBE[(t,c)][cells].sum(axis=0)
            nsl=A[:,1].sum(); ex=sum(A[ps,2]*R_ref[(t,c)][ps] for ps in (0,1))
            out[f'{t}_{c}_d']=float(nsl/ex-1) if ex>0 else np.nan
            if c=='main': out[f'{t}_nsl']=int(nsl); out[f'{t}_exp']=float(ex)
            for ps,nm in ((0,'S'),(1,'N')):
                if c=='main' and A[ps,2]>0: out[f'{t}_main_{nm}_d']=float(A[ps,1]/(A[ps,2]*R_ref[(t,c)][ps])-1); out[f'{t}_main_{nm}_n']=int(A[ps,1])
    return out
nullrows=pl.read_parquet(os.path.join(OUT,'c16_null_rotations.parquet'))
NULL={}
for name,seed in (('band',16016),('tube',16017)):
    rots=Rotation.random(400000,random_state=seed); U,r=FOOT[name]
    ks=nullrows.filter(pl.col('footprint')==name)['rot'].to_list()
    NULL[name]=pl.DataFrame([evaluate(rots[k].apply(U),r) for k in ks])
    NULL[name].write_parquet(os.path.join(OUT,f'c16_null_full_{name}.parquet'))
print('null re-evaluation done',round(time.time()-t0,1),'s')
# ---------------- SINGLE EVALUATION OF THE GA FOOTPRINTS ----------------
GA={name:evaluate(*FOOT[name]) for name in FOOT}
res={'R_ref':{f'{k[0]}|{k[1]}':v for k,v in R_ref.items()},'R_abs':float(R_abs),'GA':GA,'tests':{}}
for name in FOOT:
    N=NULL[name]
    for t in TR:
        nn=N.filter(pl.col(f'{t}_cov')>=0.8)
        for c in CONF:
            col=f'{t}_{c}_d'
            if col not in nn.columns or col not in GA[name]: continue
            v=nn[col].drop_nans().to_numpy(); m,sd=v.mean(),v.std(ddof=1)
            obs=GA[name][col]
            ub=obs-m+np.quantile(v-m,0.95)
            entry={'obs':obs,'null_mean':float(m),'null_sd':float(sd),'z':float((obs-m)/sd),'p_upper':float((np.sum(v>=obs)+1)/(len(v)+1)),'n_null':int(len(v)),'UB95':float(ub)}
            if c=='main':
                entry['UB95_delta_m']=float(ub/BIAS[t])
                # absorber regression (mundane prediction)
                x=nn['d_abs'].to_numpy(); y=nn[col].to_numpy(); ok=np.isfinite(x)&np.isfinite(y)
                b1,b0=np.polyfit(x[ok],y[ok],1); resid=y[ok]-(b0+b1*x[ok]); rs=resid.std(ddof=2)
                pred=b0+b1*GA[name]['d_abs']
                entry.update({'reg_slope':float(b1),'reg_int':float(b0),'reg_resid_sd':float(rs),'d_abs_GA':GA[name]['d_abs'],'mundane_pred':float(pred),'z_vs_mundane':float((obs-pred)/rs),
                              'd_abs_null_mean':float(np.nanmean(x)),'d_abs_null_sd':float(np.nanstd(x)),'z_abs_GA':float((GA[name]['d_abs']-np.nanmean(x))/np.nanstd(x))})
                # null restricted to mostly-N rotations
                if f'{t}_fracN' in nn.columns:
                    vN=nn.filter(pl.col(f'{t}_fracN')>0.5)[col].drop_nans().to_numpy()
                    if len(vN)>=20: entry['null_N_only']={'n':int(len(vN)),'mean':float(vN.mean()),'sd':float(vN.std(ddof=1)),'z':float((obs-vN.mean())/vN.std(ddof=1))}
            res['tests'][f'{name}|{t}|{c}']=entry
            print(name,t,c,{k:(round(v,4) if isinstance(v,float) else v) for k,v in entry.items() if k!='null_N_only'}, entry.get('null_N_only',''))
json.dump(res,open(os.path.join(OUT,'c16_GA_evaluation.json'),'w'),indent=1,default=float)
print('GA raw:',json.dumps({n:{k:v for k,v in GA[n].items() if ('nsl' in k or 'exp' in k or 'cov' in k or 'abs' in k or '_N_' in k or '_S_' in k)} for n in GA},default=float))
print('done',round(time.time()-t0,1),'s')
