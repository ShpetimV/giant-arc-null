import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, time, requests
import polars as pl
outdir=DATA
os.makedirs(outdir,exist_ok=True)
base='https://wwwmpa.mpa-garching.mpg.de/SDSS/MgII/'
fn='SDSS_DR16_QSO_based_MgII_Absorber_Catalog.fits'
dst=os.path.join(outdir,fn)
t0=time.time()
if not os.path.exists(dst):
    h=requests.head(base+'fits_files/'+fn,timeout=60,allow_redirects=True)
    print('HEAD',h.status_code,h.headers.get('content-length'))
    with requests.get(base+'fits_files/'+fn,stream=True,timeout=300) as r:
        r.raise_for_status()
        with open(dst+'.part','wb') as f:
            for chunk in r.iter_content(1<<20): f.write(chunk)
    os.replace(dst+'.part',dst)
print('size MB',os.path.getsize(dst)/1e6, round(time.time()-t0,1),'s')
from astropy.io import fits
with fits.open(dst,memmap=True) as hd:
    for i,h in enumerate(hd):
        print(i,h.name,getattr(h,'data',None) is not None and h.data is not None and len(h.data))
    d=hd[1].data
    print(hd[1].columns.names)
    print(d[:3])
# DESI zall columns of interest
sch=pl.read_parquet_schema(os.path.join(DATA,'desi_zall.parquet'))
print([k for k in sch if any(s in k for s in ['target','photsys','tsnr','obscond','ebv','fiberassign','release','brick','zcat','deltachi2'])])
