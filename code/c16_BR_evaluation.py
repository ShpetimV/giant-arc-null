import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json, time
import numpy as np, polars as pl
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
t0=time.time()
OUT=RESULTS
Z=np.load(os.path.join(OUT,'c16_cellcounts.npz')); cell=Z['cell']; ctree=cKDTree(cell); NC=len(cell)
FP=json.load(open(os.path.join(OUT,'c16_footprints.json'))); DC=FP['DC']
dens=json.load(open(os.path.join(OUT,'c16_null_summary.json')))['density_per_cell']
TR=['desi_lrg','desi_elg','eboss_lrg']; BIAS={'desi_lrg':2.0,'desi_elg':1.3,'eboss_lrg':2.3}
T=pl.read_parquet(os.path.join(OUT,'c16_tracers_ngc.parquet'))
def unitvec(ra,dec):
    ra=np.radians(ra);dec=np.radians(dec)
    return np.stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)],axis=-1)
CONF={'main':((0.742,0.862),((0.62,0.70),(0.90,0.98))),'altside':((0.742,0.862),((0.66,0.72),(0.88,0.94)))}
def cube(ra,dec,z,ps,conf):
    sl,sb=CONF[conf]; _,ci=ctree.query(unitvec(ra,dec),workers=-1)
    code=np.zeros(len(z),dtype=np.int64); code[(z>=sl[0])&(z<=sl[1])]=1
    for a,b in sb: code[(z>=a)&(z<=b)]=2
    arr=np.zeros((NC,2,3),dtype=np.int32); np.add.at(arr,(ci,ps,code),1); return arr
CUBE={}
for t in TR:
    s=T.filter(pl.col('tracer')==t); ps=(s['photsys'].to_numpy()=='N').astype(np.int64)
    for c in CONF: CUBE[(t,c)]=cube(s['target_ra'].to_numpy(),s['target_dec'].to_numpy(),s['z'].to_numpy(),ps,c)
TOT={t:CUBE[(t,'main')].sum(axis=(1,2)) for t in TR}
R_ref={(t,c):[CUBE[(t,c)][:,ps,1].sum()/max(CUBE[(t,c)][:,ps,2].sum(),1) for ps in (0,1)] for t in TR for c in CONF}
M=json.load(open(os.path.join(OUT,'c16_BR_members_digitised.json')))['members']
def pos(lst,matched_only=False):
    out=[]
    for r in lst:
        if r['sep_deg']<0.1: out.append((r['ra_abs'],r['dec_abs']))
        elif not matched_only: out.append((r['ra_fig'],r['dec_fig']))
    return np.array(out)
br=pos(M['blue']); fil=pos(M['orange']); add=pos(M['black'],matched_only=True)
rdeg=np.degrees(47.5/DC)
FOOT={'BR':unitvec(br[:,0],br[:,1]),'BRall':unitvec(*np.vstack([br,fil,add]).T)}
print('n points BR',len(br),' BRall',len(np.vstack([br,fil,add])),' disc r deg',round(rdeg,3))
def evaluate(U):
    rc=2*np.sin(np.radians(rdeg)/2)
    L=[np.asarray(l,dtype=np.int64) for l in ctree.query_ball_point(U,rc)]
    out={}
    for t in TR:
        nall=np.array([TOT[t][l].sum() for l in L]); exp=np.array([dens[t]*len(l) for l in L]); cov=nall>=0.3*exp
        out[f'{t}_cov']=float(cov.mean())
        if cov.sum()==0: continue
        cells=np.unique(np.concatenate([L[k] for k in np.where(cov)[0]])); out[f'{t}_ncell']=int(len(cells))
        for c in CONF:
            A=CUBE[(t,c)][cells].sum(axis=0); nsl=A[:,1].sum(); ex=sum(A[ps,2]*R_ref[(t,c)][ps] for ps in (0,1))
            out[f'{t}_{c}_d']=float(nsl/ex-1) if ex>0 else np.nan
            if c=='main': out[f'{t}_nsl']=int(nsl)
    return out
NULL={}
for name,seed in (('BR',16018),('BRall',16019)):
    U=FOOT[name]; cen=U.mean(0); cen/=np.linalg.norm(cen); maxr=np.degrees(np.arccos(np.clip(U@cen,-1,1))).max()+rdeg
    rots=Rotation.random(300000,random_state=seed); cr=rots.apply(cen)
    cra=np.degrees(np.arctan2(cr[:,1],cr[:,0]))%360; cdec=np.degrees(np.arcsin(cr[:,2]))
    pre=np.where((cra>105)&(cra<265)&(cdec>-5)&(cdec<75))[0]; rows=[]
    for k in pre:
        Ur=rots[int(k)].apply(U)
        if np.degrees(np.arccos(np.clip(Ur@cen,-1,1))).min()<maxr+3: continue
        o=evaluate(Ur); o['rot']=int(k); rows.append(o)
        if len(rows)>=2500: break
    NULL[name]=pl.DataFrame(rows); NULL[name].write_parquet(os.path.join(OUT,f'c16_null_{name}.parquet'))
print('nulls done',round(time.time()-t0,1),'s')
# ---- single evaluation ----
cell_deg2=41252.96/NC; mpc2=(DC*np.pi/180)**2; depth=338.218; rho_m=3.6718e10
res={}
for name in FOOT:
    ga=evaluate(FOOT[name]); res[name]={'GA_raw':ga}
    for t in TR:
        if ga.get(f'{t}_cov',0)<0.8: res[name][t]={'evaluable':False,'cov':ga.get(f'{t}_cov',0)}; print(name,t,'not evaluable, cov',round(ga.get(f'{t}_cov',0),3)); continue
        nn=NULL[name].filter(pl.col(f'{t}_cov')>=0.8)
        e={'evaluable':True,'cov':ga[f'{t}_cov']}
        for c in CONF:
            v=nn[f'{t}_{c}_d'].drop_nans().to_numpy(); m,sd=v.mean(),v.std(ddof=1); obs=ga[f'{t}_{c}_d']
            e[c]={'obs':obs,'null_mean':float(m),'null_sd':float(sd),'z':float((obs-m)/sd),'n_null':int(len(v)),'UB95':float(obs-m+np.quantile(v-m,0.95)),'max_null':float(v.max())}
        area=ga[f'{t}_ncell']*cell_deg2; Mmean=area*mpc2*depth*rho_m
        e['area_deg2']=area; e['M_mean']=Mmean; e['UB95_delta_m']=e['main']['UB95']/BIAS[t]; e['M_excess_UB95']=e['UB95_delta_m']*Mmean
        e['claimed_pred_delta']=BIAS[t]*6.0e17/Mmean; e['exclusion_factor']=6.0e17/e['M_excess_UB95']
        res[name][t]=e
        print(name,t,{k:(round(v,4) if isinstance(v,float) else v) for k,v in e.items() if k not in('main','altside')})
        print('   main',{k:round(v,4) if isinstance(v,float) else v for k,v in e['main'].items()}); print('   altside',{k:round(v,4) if isinstance(v,float) else v for k,v in e['altside'].items()})
json.dump(res,open(os.path.join(OUT,'c16_BR_evaluation.json'),'w'),indent=1,default=float)
print('done',round(time.time()-t0,1),'s')
