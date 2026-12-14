import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json
import numpy as np, polars as pl
from scipy.ndimage import gaussian_filter
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT=RESULTS
T=pl.read_parquet(os.path.join(OUT,'c16_tracers_ngc.parquet')).filter(pl.col('tracer')=='eboss_lrg')
M=json.load(open(os.path.join(OUT,'c16_BR_members_digitised.json')))['members']
E=json.load(open(os.path.join(OUT,'c16_BR_evaluation.json')))
ra,dec,z=T['target_ra'].to_numpy(),T['target_dec'].to_numpy(),T['z'].to_numpy()
box=(ra>195)&(ra<240)&(dec>35)&(dec<62)
ins=box&(z>=0.742)&(z<=0.862); side=box&(((z>=0.62)&(z<=0.70))|((z>=0.90)&(z<=0.98)))
bx=np.arange(195,240.01,0.5); by=np.arange(35,62.01,0.5)
Hs,_,_=np.histogram2d(ra[ins],dec[ins],bins=[bx,by]); Hb,_,_=np.histogram2d(ra[side],dec[side],bins=[bx,by])
Ss=gaussian_filter(Hs,3); Sb=gaussian_filter(Hb,3); Rref=1.0574
dmap=np.where(Sb>0.3*np.median(Sb[Sb>0]),Ss/(Sb*Rref)-1,np.nan)
fig,ax=plt.subplots(1,2,figsize=(14,6))
im=ax[0].imshow(dmap.T,origin='lower',extent=[195,240,35,62],cmap='RdBu_r',vmin=-0.6,vmax=0.6,aspect=1/np.cos(np.radians(48)))
plt.colorbar(im,ax=ax[0],fraction=0.04,label='eBOSS LRG slice overdensity (1.5 deg smoothing)')
for k,c,mk in (('blue','k','o'),('orange','orange','s')):
    p=np.array([[r['ra_abs'] if r['sep_deg']<0.1 else r['ra_fig'], r['dec_abs'] if r['sep_deg']<0.1 else r['dec_fig']] for r in M[k]])
    ax[0].plot(p[:,0],p[:,1],mk,mfc='none',mec=c,ms=6,label={'blue':'BR members (Lopez+24 Fig.2)','orange':'inner filament'}[k])
ax[0].set_xlim(240,195); ax[0].set_xlabel('RA (deg; east left)'); ax[0].set_ylabel('Dec (deg)'); ax[0].legend(fontsize=8,loc='lower left')
ax[0].set_title('Big Ring field, z=0.742-0.862, eBOSS LRG (side-band normalised)')
for i,name in enumerate(['BR','BRall']):
    N=pl.read_parquet(os.path.join(OUT,f'c16_null_{name}.parquet')).filter(pl.col('eboss_lrg_cov')>=0.8)['eboss_lrg_main_d'].drop_nans().to_numpy()
    e=E[name]['eboss_lrg']
    ax[1].hist(N,bins=40,histtype='step',lw=1.5,label=f'{name} null (n={len(N)}, sd={N.std():.3f})')
    ax[1].axvline(e['main']['obs'],color=['r','m'][i],lw=2,label=f"{name} observed {e['main']['obs']:+.3f}")
    ax[1].axvline(e['claimed_pred_delta'],color=['r','m'][i],ls='--',lw=1.2,label=f"{name} claimed-excess prediction {e['claimed_pred_delta']:.2f}")
ax[1].set_xlabel('delta (eBOSS LRG)'); ax[1].legend(fontsize=8); ax[1].set_title('Rotation nulls vs observed and claimed-excess prediction')
plt.tight_layout(); plt.savefig(os.path.join(OUT,'c16_fig_BR.png'),dpi=100); plt.close(); print('ok')
