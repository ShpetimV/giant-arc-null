import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from paths import RESULTS, DATA, FIGS
import os, json
import numpy as np, polars as pl
from PIL import Image
from scipy import ndimage
OUT=RESULTS
im=np.asarray(Image.open(os.path.join(FIGS,'BR_topcat_visually_identified.png')).convert('RGB')).astype(int)
H,W,_=im.shape; print('image',W,H)
R,G,B=im[...,0],im[...,1],im[...,2]
masks={'blue':(B>200)&(R<160)&(G<160)&(B-R>60),
       'orange':(R>200)&(G>110)&(G<200)&(B<160)&(R-B>60),
       'black':(R<70)&(G<70)&(B<70)}
# plot interior: find frame -> restrict to x<0.76W (exclude legend) and inside axes rows
pts={}
for k,m in masks.items():
    m=m.copy(); m[:, int(0.76*W):]=False
    lab,n=ndimage.label(m)
    objs=ndimage.find_objects(lab)
    cents=[]
    for i,sl in enumerate(objs):
        area=(lab[sl]==i+1).sum(); hgt=sl[0].stop-sl[0].start; wid=sl[1].stop-sl[1].start
        if 40<=area<=400 and 6<=hgt<=22 and 6<=wid<=22:
            cy,cx=ndimage.center_of_mass(lab==i+1); cents.append((cx,cy,area))
    pts[k]=np.array(cents); print(k,'blobs',len(cents))
# initial calibration from approximate tick positions (shown 900px -> original scale 1049/900)
s=W/900.
x208,x222=88*s,662*s; y55,y45=22*s,605*s
def px2sky(x,y,p): return p[0]+p[1]*x, p[2]+p[3]*y
p=[208-(x208)*(14/(x222-x208)), 14/(x222-x208), 55-(y55)*(-10/(y45-y55)), -10/(y45-y55)]
ab=pl.read_parquet(os.path.join(DATA,'anand21_mgii.parquet')).filter(pl.col('Z_ABS').is_between(0.742,0.862)&pl.col('RA_QSO').is_between(206,225)&pl.col('DEC_QSO').is_between(43,57))
ara,adec,az,aew=ab['RA_QSO'].to_numpy(),ab['DEC_QSO'].to_numpy(),ab['Z_ABS'].to_numpy(),ab['REST_EW_MGII_2796'].to_numpy()
allp=np.vstack([pts[k][:,:2] for k in pts if len(pts[k])])
for it in range(4):
    ra,dec=px2sky(allp[:,0],allp[:,1],p)
    d=np.hypot((ra[:,None]-ara[None,:])*np.cos(np.radians(dec[:,None])),dec[:,None]-adec[None,:])
    j=d.argmin(1); dm=d[np.arange(len(j)),j]; ok=dm<(0.4 if it==0 else 0.15)
    A=np.c_[np.ones(ok.sum()),allp[ok,0]]; p[0],p[1]=np.linalg.lstsq(A,ara[j[ok]],rcond=None)[0]
    A=np.c_[np.ones(ok.sum()),allp[ok,1]]; p[2],p[3]=np.linalg.lstsq(A,adec[j[ok]],rcond=None)[0]
    print('iter',it,'matched',ok.sum(),'of',len(allp),'median sep deg',round(float(np.median(dm[ok])),4))
res={}
for k in pts:
    if not len(pts[k]): continue
    ra,dec=px2sky(pts[k][:,0],pts[k][:,1],p)
    d=np.hypot((ra[:,None]-ara[None,:])*np.cos(np.radians(dec[:,None])),dec[:,None]-adec[None,:])
    j=d.argmin(1); dm=d[np.arange(len(j)),j]
    res[k]=[{'ra_fig':float(ra[i]),'dec_fig':float(dec[i]),'sep_deg':float(dm[i]),'ra_abs':float(ara[j[i]]),'dec_abs':float(adec[j[i]]),'z_abs':float(az[j[i]]),'ew':float(aew[j[i]])} for i in range(len(ra))]
    seps=np.array([r['sep_deg'] for r in res[k]])
    print(k,'n',len(ra),'matched<0.1deg',int((seps<0.1).sum()),'RA',round(ra.min(),2),round(ra.max(),2),'Dec',round(dec.min(),2),round(dec.max(),2))
json.dump({'calib':p,'members':res},open(os.path.join(OUT,'c16_BR_members_digitised.json'),'w'),indent=1)
bl=np.array([[r['ra_fig'],r['dec_fig']] for r in res['blue']])
print('BR blue centroid RA,Dec',bl.mean(0).round(3))
