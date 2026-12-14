import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import time
import polars as pl
t0=time.time()
p=os.path.join(DATA,'desi_zall.parquet')
lf=pl.scan_parquet(p).filter(pl.col('zcat_primary') & (pl.col('zwarn')==0) & (pl.col('survey')=='main') & (pl.col('program')=='dark')
   & pl.col('target_ra').is_between(120,250) & pl.col('target_dec').is_between(-10,60) & (pl.col('spectype')=='GALAXY'))
df=lf.select(['target_ra','target_dec','z']).collect()
print(round(time.time()-t0,1),'s', df.height)
df=df.with_columns((pl.col('target_ra')//10*10).alias('ra10'),(pl.col('target_dec')//5*5).alias('dec5'))
pl.Config.set_tbl_cols(40); pl.Config.set_tbl_width_chars(400); pl.Config.set_tbl_rows(40)
for lo,hi,name in [(0.742,0.862,'GA slice'),(1.20,1.35,'HLQG slice')]:
    g=df.filter(pl.col('z').is_between(lo,hi)).group_by(['ra10','dec5']).len()
    piv=g.pivot(values='len', index='dec5', on='ra10').sort('dec5',descending=True)
    cols=['dec5']+sorted([c for c in piv.columns if c!='dec5'], key=lambda s: float(s))
    print(name, '(counts per 10x5 deg cell; full cell = 50 deg2)'); print(piv.select(cols).fill_null(0))
