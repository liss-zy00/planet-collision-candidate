"""Flux of a star in SPHEREx spectral image cutouts: joint fit of the star, its Gaia neighbours and a flat background, with the point source shape stored in each file.
usage: spherex_photometry.py FOLDER_WITH_CUTOUTS GAIA_NEIGHBOURS.csv OUTPUT.csv SOURCE_ID[,SOURCE_ID...]
The Gaia file needs source_id, ra, dec, pmra, pmdec, phot_rp_mean_mag. A neighbour closer than 1.05 pixels is tied to the star by its Gaia flux ratio."""
import logging; logging.disable(50)
import sys,glob,os,warnings,numpy as np,pandas as pd; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from concurrent.futures import ProcessPoolExecutor as X
RUIM=sum(1<<b for b in(0,1,2,6,9,10,11,14,15,17,19,20,22,23,24,25,26,27,28))   # every flag except dichroic, full sample and source
def um(a):
    f,V,ids=a
    try: h=fits.open(f)
    except Exception: return []
    H=h['IMAGE'].header; w=WCS(H); I=h['IMAGE'].data-h['ZODI'].data; F=h['FLAGS'].data; S=h['VARIANCE'].data; ny,nx=I.shape
    yy,xx=np.mgrid[:ny,:nx]; an=(H['MJD-AVG']-57388.0)/365.25   # Gaia J2016
    ra=V.ra+V.pmra.fillna(0)*an/3.6e6/np.cos(np.radians(V.dec)); de=V.dec+V.pmdec.fillna(0)*an/3.6e6
    x,y=w.all_world2pix(ra,de,0); E=h['EPSF'].data; ov=h['EPSF'].header.get('OVSMPX',5)
    ax=w.proj_plane_pixel_scales(); 
    import astropy.units as u; ps=(ax[0]*ax[1]).to(u.sr).value*1e9
    ww=WCS(H,fobj=h,key='W'); ww.sip=None; out=[]
    for sid in ids:
        k=int(np.where(V.source_id==sid)[0][0]); x0,y0=x[k],y[k]
        if not(3<x0<nx-4 and 3<y0<ny-4): continue
        px=1+x0-H['CRPIX1A']; py=1+y0-H['CRPIX2A']; z=np.argmin((px-E['XCENTER'])**2+(py-E['YCENTER'])**2); P=np.array(E['EPSF'][z],float).reshape(33,33); c=16
        d=np.hypot(xx-x0,yy-y0); m=(d<7.5)&((F&RUIM)==0)&np.isfinite(I)&(S>0); perto=(d<1.6)
        if m.sum()<70 or ((F&RUIM)!=0)[perto].any(): continue
        def forma(a,b):
            t=map_coordinates(P,[(yy[m]-b)*ov+c,(xx[m]-a)*ov+c],order=1,cval=0); n=map_coordinates(P,[(yy-b).ravel()*ov+c,(xx-a).ravel()*ov+c],order=1,cval=0).sum(); return t/n if n>0 else t
        sd=np.hypot(x-x0,y-y0); col=[j for j in np.where((sd<1.05)&(np.arange(len(V))!=k))[0] if V.phot_rp_mean_mag.values[j]<18.3]; raz=[1.15*10**(-.4*(V.phot_rp_mean_mag.values[j]-V.phot_rp_mean_mag.values[k])) for j in col]
        q=np.where((sd<10.5)&(sd>=1.05)&(np.arange(len(V))!=k))[0]; q=q[np.argsort(V.phot_rp_mean_mag.values[q])]; usa=[]
        for j in q:                                          # neighbours closer than 0.6 pixel to each other are merged
            if all(np.hypot(x[j]-x[l],y[j]-y[l])>.6 for l in usa): usa.append(j)
        usa=[j for j in usa if V.phot_rp_mean_mag.values[j]<18.3]
        A=np.c_[(forma(x0,y0)+sum((R*forma(x[j],y[j]) for j,R in zip(col,raz)),0.))/(1+sum(raz)),np.ones(m.sum()),*[forma(x[j],y[j]) for j in usa]]; b=I[m]; e=np.sqrt(S[m]); ok=np.ones(len(b),bool)
        for it in range(4):
            Aw=A[ok]/e[ok,None]; C=np.linalg.pinv(Aw.T@Aw); s=C@(Aw.T@(b[ok]/e[ok])); r=(b-A@s)/e; g=1.4826*np.median(np.abs(r[ok])); n2=np.abs(r)<max(4,4*g)
            if (n2==ok).all(): break
            ok=n2
        chi=np.sum(r[ok]**2)/max(1,ok.sum()-A.shape[1]); l,bw=[t.to(u.um).value for t in ww.pixel_to_world(x0,y0)]
        out.append(dict(source_id=sid,mjd=H['MJD-AVG'],det=H['DETECTOR'],lam=float(l),bw=float(bw),f=s[0]*ps,ef=np.sqrt(C[0,0]*max(1,chi))*ps,chi2=chi,npix=int(ok.sum()),nviz=len(usa),coladas=len(col),xd=px,yd=py,arq=os.path.basename(f)[:40]))
    return out
if __name__=='__main__':
    V=pd.read_csv(sys.argv[2]); V=V[V.phot_rp_mean_mag.notna()].reset_index(drop=True); ids=[int(i) for i in sys.argv[4].split(',')]
    fs=glob.glob(sys.argv[1]+'/*.fits')
    with X(4) as ex: r=[z for o in ex.map(um,[(f,V,ids) for f in fs],chunksize=4) for z in o]
    d=pd.DataFrame(r).sort_values(['source_id','lam']); d.to_csv(sys.argv[3],index=False); print(len(fs),'images',len(d),'measurements'); print(d.groupby(['source_id','det']).agg(n=('f','size'),lam=('lam','median'),f=('f','median'),ef=('ef','median'),chi=('chi2','median')).round(3).to_string())
