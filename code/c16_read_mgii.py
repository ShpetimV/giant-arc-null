import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os
import numpy as np, polars as pl
from astropy.io import fits
src=os.path.join(DATA,'SDSS_DR16_QSO_based_MgII_Absorber_Catalog.fits.part')
print('size MB',os.path.getsize(src)/1e6)
with fits.open(src,memmap=False) as hd:
    print([ (i,h.name, (h.data.shape if h.data is not None else None)) for i,h in enumerate(hd)])
    cols=hd[1].columns
    print(cols.names)
    d=hd[1].data
    print(cols.formats)
# keep it as parquet in our cycle dir (new file, no delete needed)
tab={}
for n in cols.names:
    a=np.asarray(d[n])
    if a.ndim==1: tab[n]=a.astype(a.dtype.newbyteorder('=')) if a.dtype.byteorder not in ('=','|') else a
df=pl.DataFrame(tab)
print(df.head(3))
print(df.describe())
df.write_parquet(os.path.join(DATA,'anand21_mgii.parquet'))
sch=pl.read_parquet_schema(os.path.join(DATA,'desi_zall.parquet'))
print([k for k in sch if any(s in k for s in ['target','photsys','tsnr','obscond','ebv','release','zcat','deltachi2','priority'])])
