import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json
import numpy as np, polars as pl
from astropy.cosmology import FlatLambdaCDM
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT=RESULTS
E=json.load(open(os.path.join(OUT,'c16_GA_evaluation.json')))
cos=FlatLambdaCDM(H0=70,Om0=0.27)
DC=cos.comoving_distance(0.802).value; depth=(cos.comoving_distance(0.862)-cos.comoving_distance(0.742)).value
mpc2_per_deg2=(DC*np.pi/180)**2
rho_m=0.27*cos.critical_density0.to('Msun/Mpc3').value
cell_deg2=41252.96/400000
out={'DC':DC,'slice_depth_Mpc':depth,'Mpc2_per_deg2':mpc2_per_deg2,'rho_m_Msun_Mpc3':rho_m}
claimed=1.8e18
for fp,tr in [('band','desi_lrg'),('band','eboss_lrg'),('band','desi_elg'),('tube','desi_lrg'),('tube','eboss_lrg'),('tube','desi_elg')]:
    nc=E['GA'][fp].get(f'{tr}_ncell') if f'{tr}_ncell' in E['GA'][fp] else None
    t=E['tests'][f'{fp}|{tr}|main']
    # covered-cell area from re-evaluation (ncell not stored in GA dict) -> use null file of GA coverage
    out[f'{fp}|{tr}']={'obs':t['obs'],'null_mean':t['null_mean'],'null_sd':t['null_sd'],'z':t['z'],'UB95_delta':t['UB95'],'UB95_delta_m':t['UB95_delta_m']}
cov=json.load(open(os.path.join(OUT,'c16_null_summary.json')))['ga_coverage']
for fp in ['band','tube']:
    for tr in ['desi_lrg','eboss_lrg','desi_elg']:
        area=cov[fp][tr]['ncell']*cell_deg2; V=area*mpc2_per_deg2*depth; Mmean=V*rho_m
        o=out[f'{fp}|{tr}']; o.update({'area_deg2':area,'V_Mpc3':V,'M_mean_Msun':Mmean,'delta_m_if_claimed_excess_inside':claimed/Mmean,
              'M_excess_UB95_Msun':o['UB95_delta_m']*Mmean,'exclusion_factor':claimed/(o['UB95_delta_m']*Mmean)})
for k,v in out.items(): print(k, {a:(float('%.4g'%b) if isinstance(b,(float,int)) else b) for a,b in v.items()} if isinstance(v,dict) else round(v,3))
json.dump(out,open(os.path.join(OUT,'c16_mass_bounds.json'),'w'),indent=1)
# null histograms
fig,axs=plt.subplots(2,3,figsize=(14,7))
for i,fp in enumerate(['band','tube']):
    N=pl.read_parquet(os.path.join(OUT,f'c16_null_full_{fp}.parquet'))
    for j,tr in enumerate(['desi_lrg','desi_elg','eboss_lrg']):
        v=N.filter(pl.col(f'{tr}_cov')>=0.8)[f'{tr}_main_d'].drop_nans().to_numpy()
        a=axs[i,j]; a.hist(v,bins=40,color='0.6')
        obs=E['tests'][f'{fp}|{tr}|main']['obs']; a.axvline(obs,color='r',lw=2,label=f'GA {obs:+.3f}')
        b={'desi_lrg':2.0,'desi_elg':1.3,'eboss_lrg':2.3}[tr]
        pred=b*out[f'{fp}|{tr}']['delta_m_if_claimed_excess_inside']
        a.axvline(min(pred,0.95),color='b',ls='--',lw=1.5,label=f'claimed-excess pred {pred:.2f}'+(' (off-scale)' if pred>0.95 else ''))
        a.set_xlim(-0.4,1.0); a.set_title(f'{fp} / {tr}: null n={len(v)}, sd={v.std():.3f}'); a.legend(fontsize=8)
plt.tight_layout(); plt.savefig(os.path.join(OUT,'c16_fig_null_vs_GA.png'),dpi=100); plt.close()
print('fig saved')
