import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json, time
import numpy as np, polars as pl
from scipy.spatial import cKDTree
t0=time.time()
OUT=RESULTS
SL=(0.742,0.862); SB=((0.62,0.70),(0.90,0.98))
def unitvec(ra,dec):
    ra=np.radians(ra);dec=np.radians(dec)
    return np.stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)],axis=-1)
zall=os.path.join(DATA,'desi_zall.parquet')
d=pl.scan_parquet(zall).filter(pl.col('zcat_primary') & (pl.col('zwarn')==0) & (pl.col('survey')=='main') & (pl.col('program')=='dark')
   & (pl.col('spectype')=='GALAXY') & pl.col('z').is_between(0.4,1.1) & pl.col('target_ra').is_between(100,270) & pl.col('target_dec').is_between(-15,85)
  ).select(['targetid','target_ra','target_dec','z','desi_target','photsys','deltachi2']).collect()
lrg=d.filter(((pl.col('desi_target')&1)>0)&(pl.col('deltachi2')>15)).with_columns(pl.lit('desi_lrg').alias('tracer'))
elg=d.filter(((pl.col('desi_target')&2)>0)&((pl.col('desi_target')&1)==0)&(pl.col('deltachi2')>25)).with_columns(pl.lit('desi_elg').alias('tracer'))
sp=pl.scan_parquet(os.path.join(DATA,'sdss_specobj.parquet')).filter((pl.col('specprimary')==1)&(pl.col('class')=='GALAXY')&(pl.col('zwarning')==0)
   &(pl.col('survey')=='eboss')&(pl.col('programname')=='eboss')&(pl.col('sourcetype')=='LRG')&pl.col('z').is_between(0.4,1.1)
   &pl.col('plug_ra').is_between(100,270)).select(['specobjid','plug_ra','plug_dec','z']).collect()
eb=sp.rename({'plug_ra':'target_ra','plug_dec':'target_dec'}).with_columns(pl.lit('S').alias('photsys'),pl.lit('eboss_lrg').alias('tracer'))
cols=['target_ra','target_dec','z','photsys','tracer']
cast=lambda df: df.select(cols).with_columns(pl.col('target_ra').cast(pl.Float64),pl.col('target_dec').cast(pl.Float64),pl.col('z').cast(pl.Float64))
T=pl.concat([cast(lrg),cast(elg),cast(eb)])
T.write_parquet(os.path.join(OUT,'c16_tracers_ngc.parquet'))
NC=400000
i=np.arange(NC)+0.5
phi=np.arccos(1-2*i/NC); th=np.pi*(1+5**0.5)*i
cell=np.stack([np.cos(th)*np.sin(phi),np.sin(th)*np.sin(phi),np.cos(phi)],axis=-1)
ctree=cKDTree(cell)
counts={}
for tr in ['desi_lrg','desi_elg','eboss_lrg']:
    s=T.filter(pl.col('tracer')==tr)
    u=unitvec(s['target_ra'].to_numpy(),s['target_dec'].to_numpy())
    _,ci=ctree.query(u,workers=-1)
    z=s['z'].to_numpy()
    code=np.zeros(len(z),dtype=np.int64)
    code[(z>=SL[0])&(z<=SL[1])]=1
    code[((z>=SB[0][0])&(z<=SB[0][1]))|((z>=SB[1][0])&(z<=SB[1][1]))]=2
    ps=(s['photsys'].to_numpy()=='N').astype(np.int64)
    arr=np.zeros((NC,2,3),dtype=np.int32)
    np.add.at(arr,(ci,ps,code),1)
    counts[tr]=arr
    print(tr,len(z),'counts [ps S,N][other,slice,side]:',arr.sum(axis=0).tolist())
np.savez_compressed(os.path.join(OUT,'c16_cellcounts.npz'),cell=cell,**counts)
print('saved',round(time.time()-t0,1),'s')
