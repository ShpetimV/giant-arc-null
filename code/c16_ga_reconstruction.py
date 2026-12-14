import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json, time
import numpy as np, polars as pl
from astropy.cosmology import FlatLambdaCDM
from scipy.spatial import cKDTree
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
t0=time.time()
OUT=RESULTS
cos=FlatLambdaCDM(H0=70,Om0=0.27)
ab=pl.read_parquet(os.path.join(DATA,'anand21_mgii.parquet'))
ab=ab.filter((pl.col('Z_ABS')>0.3)&(pl.col('REST_EW_MGII_2796')>0))
# remove associated absorbers (within 5000 km/s of the quasar)
c=299792.458
ab=ab.with_columns((c*((1+pl.col('Z_QSO'))**2-(1+pl.col('Z_ABS'))**2)/((1+pl.col('Z_QSO'))**2+(1+pl.col('Z_ABS'))**2)).alias('vsep'))
ab=ab.filter(pl.col('vsep')>5000)
ab=ab.unique(subset=['PARENT_QSO_ID','Z_ABS'])
print('absorbers after cuts',ab.height)
GA_RA,GA_DEC=215.405,38.361
def unitvec(ra,dec):
    ra=np.radians(ra);dec=np.radians(dec)
    return np.stack([np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)],axis=-1)
def angsep(ra1,dec1,ra2,dec2):
    u1=unitvec(np.atleast_1d(ra1),np.atleast_1d(dec1));u2=unitvec(np.atleast_1d(ra2),np.atleast_1d(dec2))
    return np.degrees(np.arccos(np.clip(u1@u2.T,-1,1)))
def slhc(sub,link):
    D=cos.comoving_distance(sub['Z_ABS'].to_numpy()).value
    X=unitvec(sub['RA_QSO'].to_numpy(),sub['DEC_QSO'].to_numpy())*D[:,None]
    tr=cKDTree(X);pairs=tr.query_pairs(link,output_type='ndarray')
    n=len(sub)
    g=coo_matrix((np.ones(len(pairs)),(pairs[:,0],pairs[:,1])),shape=(n,n))
    ncomp,lab=connected_components(g,directed=False)
    return lab,X
def group_extent(X):
    if len(X)<2: return 0.
    from scipy.spatial.distance import pdist
    return pdist(X).max()
res={}
slice_=(0.742,0.862)
sl=ab.filter(pl.col('Z_ABS').is_between(*slice_))
sep=angsep(sl['RA_QSO'].to_numpy(),sl['DEC_QSO'].to_numpy(),GA_RA,GA_DEC)[:,0]
field=sl.filter(pl.Series(sep<25))
print('slice absorbers (all sky)',sl.height,' field (25 deg)',field.height)
res['n_slice_allsky']=sl.height; res['n_field25']=field.height
for retention in [0.42,0.35,0.50]:
    thr=float(np.quantile(field['REST_EW_MGII_2796'].to_numpy(),1-retention))
    big=sl.filter(pl.Series(sep<40)).filter(pl.col('REST_EW_MGII_2796')>=thr)
    for link in [95,85,105]:
        lab,X=slhc(big,link)
        sepb=angsep(big['RA_QSO'].to_numpy(),big['DEC_QSO'].to_numpy(),GA_RA,GA_DEC)[:,0]
        cand=np.unique(lab[sepb<5])
        best=None
        for g in cand:
            m=lab==g
            if m.sum()<30: continue
            if best is None or m.sum()>best[1]: best=(g,m.sum())
        key=f'ret{retention}_link{link}'
        if best is None:
            sizes=sorted([int((lab==g).sum()) for g in cand],reverse=True)[:5]
            res[key]={'thr_EW':thr,'n_used':big.height,'ga_group':None,'nearby_group_sizes':sizes}
            print(key,'no >=30 group near GA; nearby sizes',sizes);continue
        m=lab==best[0]
        ext=group_extent(X[m])
        mem=big.filter(pl.Series(m))
        res[key]={'thr_EW':thr,'n_used':big.height,'n_members':int(m.sum()),'extent_Mpc':float(ext),
                  'ra_range':[float(mem['RA_QSO'].min()),float(mem['RA_QSO'].max())],'dec_range':[float(mem['DEC_QSO'].min()),float(mem['DEC_QSO'].max())],
                  'z_mean':float(mem['Z_ABS'].mean())}
        print(key,res[key])
        if retention==0.42 and link==95:
            mem.select(['RA_QSO','DEC_QSO','Z_ABS','REST_EW_MGII_2796','PARENT_QSO_ID']).write_parquet(os.path.join(OUT,'c16_ga_members_primary.parquet'))
json.dump(res,open(os.path.join(OUT,'c16_ga_reconstruction.json'),'w'),indent=1)
print('done',round(time.time()-t0,1),'s')
