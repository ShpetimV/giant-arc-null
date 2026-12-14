import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json
import numpy as np, polars as pl
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
OUT=RESULTS
E=json.load(open(os.path.join(OUT,'c16_GA_evaluation.json'))); MB=json.load(open(os.path.join(OUT,'c16_mass_bounds.json')))
EB=json.load(open(os.path.join(OUT,'c16_BR_evaluation.json')))
rho_m=3.6718e10; BG={'desi_lrg':2.0,'desi_elg':1.3,'eboss_lrg':2.3}
BABS=[1.0,1.5,2.0,2.5]
out={'note':'UB = obs - q05(null) (lower-tail Neyman bound on excess over null mean is obs - q05); predictions b_g*(delta_abs/b_abs)*(V_hull/V_F), hull assumed inside F'}
def null_vals(fp,tr):
    if fp in ('band','tube'):
        N=pl.read_parquet(os.path.join(OUT,f'c16_null_full_{fp}.parquet')).filter(pl.col(f'{tr}_cov')>=0.8)
        return N[f'{tr}_main_d'].drop_nans().to_numpy()
    N=pl.read_parquet(os.path.join(OUT,f'c16_null_{fp}.parquet')).filter(pl.col(f'{tr}_cov')>=0.8)
    return N[f'{tr}_main_d'].drop_nans().to_numpy()
claims={'GA_MST':(1.3,0.3,1.8e18/(1.3*rho_m)),'GA_CHMS':(0.9,0.6,1.8e18/(0.9*rho_m)),'BR_alphahull':(0.75,0.25,21.8e6)}
rows=[]
for fp,tr,claimset in [('tube','desi_lrg',['GA_MST','GA_CHMS']),('tube','desi_elg',['GA_MST','GA_CHMS']),('tube','eboss_lrg',['GA_MST','GA_CHMS']),
                       ('band','desi_lrg',['GA_MST','GA_CHMS']),('band','desi_elg',['GA_MST','GA_CHMS']),('band','eboss_lrg',['GA_MST','GA_CHMS']),
                       ('BR','eboss_lrg',['BR_alphahull']),('BRall','eboss_lrg',['BR_alphahull'])]:
    v=null_vals(fp,tr)
    if fp in ('band','tube'):
        obs=E['tests'][f'{fp}|{tr}|main']['obs']; VF=MB[f'{fp}|{tr}']['V_Mpc3']
    else:
        obs=EB[fp][tr]['main']['obs']; VF=EB[fp][tr]['M_mean']/rho_m
    m,sd=v.mean(),v.std(ddof=1); ub=obs-np.quantile(v,0.05); ub_old=obs-m+np.quantile(v-m,0.95)
    base={'footprint':fp,'tracer':tr,'obs':obs,'null_mean':m,'null_sd':sd,'null_max':float(v.max()),'n_null':len(v),'UB95_corrected':ub,'UB95_old':ub_old,
          'UB95_delta_m':ub/BG[tr],'UB95_Mexcess':ub/BG[tr]*rho_m*VF,'V_F':VF}
    for cl in claimset:
        da,sa,Vh=claims[cl]
        for ba in BABS:
            pred=BG[tr]*(da/ba)*min(Vh/VF,1.0)
            # implied absorber overdensity from galaxies and joint tension including the claim's own Poisson error
            fac=ba*VF/Vh/BG[tr]
            impl=(obs-m)*fac; simpl=sd*fac
            T=(da-impl)/np.sqrt(sa**2+simpl**2)
            p_emp=(np.sum(v-m>=pred-0+0*m - (obs-m) + (obs-m))+0)  # placeholder not used
            beyond=bool(pred+m>v.max())
            rows.append({**base,'claim':cl,'delta_abs':da,'sigma_abs':sa,'V_hull':Vh,'b_abs':ba,'pred_delta_g':pred,'z_point':(pred-(obs-m))/sd,
                         'pred_beyond_all_null':beyond,'implied_delta_abs':impl,'sigma_implied':simpl,'tension_incl_claim_error':T,
                         'Mexcess_claim_Msun':da/ba*rho_m*Vh,'exclusion_factor':(da/ba*rho_m*Vh)/(ub/BG[tr]*rho_m*VF)})
df=pl.DataFrame(rows)
df.write_parquet(os.path.join(OUT,'c16_bias_propagated_tension.parquet'))
show=df.filter(pl.col('tracer').is_in(['desi_lrg','eboss_lrg'])).select(['footprint','tracer','claim','b_abs','obs','null_sd','null_max','UB95_corrected','UB95_old','pred_delta_g','z_point','pred_beyond_all_null','tension_incl_claim_error','exclusion_factor'])
pl.Config.set_tbl_rows(60); pl.Config.set_tbl_cols(20); pl.Config.set_tbl_width_chars(250); pl.Config.set_float_precision(3)
print(show)
json.dump({'rows':rows},open(os.path.join(OUT,'c16_bias_propagated_tension.json'),'w'),indent=1,default=float)
# updated figure: nulls with prediction bands for b_abs 1..2.5 and corrected UB
fig,axs=plt.subplots(1,4,figsize=(18,4.2))
for a,(fp,tr,cl) in zip(axs,[('tube','desi_lrg','GA_MST'),('band','desi_lrg','GA_MST'),('tube','eboss_lrg','GA_MST'),('BR','eboss_lrg','BR_alphahull')]):
    v=null_vals(fp,tr); r=df.filter((pl.col('footprint')==fp)&(pl.col('tracer')==tr)&(pl.col('claim')==cl))
    preds=r['pred_delta_g'].to_numpy()+r['null_mean'][0]
    a.hist(v,bins=40,color='0.6',label=f'rotation null n={len(v)}')
    a.axvline(r['obs'][0],color='r',lw=2,label=f"observed {r['obs'][0]:+.3f}")
    a.axvspan(preds.min(),preds.max(),color='b',alpha=0.15,label=f'claim prediction, b_abs 2.5-1: {preds.min():.2f}-{preds.max():.2f}')
    a.axvline(r['obs'][0]-0+ (r['UB95_corrected'][0]-r['obs'][0]) + r['null_mean'][0] if False else r['UB95_corrected'][0]+r['null_mean'][0],color='k',ls=':',label=f"95% UB (excess) {r['UB95_corrected'][0]:.3f}")
    a.set_title(f'{fp} / {tr}'); a.legend(fontsize=7); a.set_xlim(-0.45,max(2.0,preds.max()+0.1) if fp=='tube' and tr=='desi_lrg' else max(1.1,preds.max()+0.1))
plt.tight_layout(); plt.savefig(os.path.join(OUT,'c16_fig_bias_propagated.png'),dpi=95); plt.close(); print('fig ok')
