"""Native pixel centers in the HiRISE planetocentric equirectangular frame."""
import argparse, hashlib, json, base64
from pathlib import Path
import numpy as np
from osgeo import gdal
gdal.UseExceptions()
p=argparse.ArgumentParser()
for k in ('hirise','hrsc','photo'): p.add_argument(k,type=Path)
p.add_argument('--output',type=Path,default=Path(__file__).with_name('registered.json'))
a=p.parse_args()
datasets={k:gdal.Open(str(getattr(a,k))) for k in ('hirise','hrsc','photo')}
h,r,o=[datasets[k] for k in ('hirise','hrsc','photo')]
assert h.RasterXSize==3014 and r.RasterXSize==1586 and o.RasterXSize==3014
hg,rg,og=[d.GetGeoTransform() for d in (h,r,o)]
R=3387887.658234; S=3396000.; d=hg[1]; cx=hg[0]+(650+1450/2)*d; cy=hg[3]-(1250+1500/2)*d
# Invert the HRSC sinusoidal projection, then forward-project planetocentric angles.
def forward(x,y):
    lat=y/S; lon=x/(S*np.cos(lat))+np.deg2rad(350)
    return R*np.cos(np.deg2rad(40))*(lon-np.deg2rad(350.54)),R*lat
def inverse(x,y):
    lat=y/R; lon=x/(R*np.cos(np.deg2rad(40)))+np.deg2rad(350.54)
    return S*np.cos(lat)*(lon-np.deg2rad(350)),S*lat
xx,yy=inverse(np.array([cx-1450*d/2,cx+1450*d/2]*2),np.repeat([cy-1500*d/2,cy+1500*d/2],2))
x0=int(np.floor((xx.min()-rg[0])/50))-2;x1=int(np.ceil((xx.max()-rg[0])/50))+2
y0=int(np.floor((rg[3]-yy.max())/50))-2;y1=int(np.ceil((rg[3]-yy.min())/50))+2
z=r.ReadAsArray(x0,y0,x1-x0,y1-y0)
assert z.dtype==np.int16
X,Y=np.meshgrid(rg[0]+(np.arange(x0,x1)+.5)*50,rg[3]-(np.arange(y0,y1)+.5)*50)
PX,PY=forward(X,Y); rx,ry=inverse(PX,PY)
assert np.max(np.hypot(rx-X,ry-Y))<1e-6
valid=(z!=-32768)&(abs(PX-cx)<=1450*d/2)&(abs(PY-cy)<=1500*d/2)
assert valid.sum()>0
base=int(z[valid].min())
# Match exact pixel centers of the orthophoto and HiRISE crop.
ox=round((hg[0]+650*d-og[0])/og[1]);oy=round((hg[3]-1250*d-og[3])/og[5])
assert abs(og[0]+ox*d-(hg[0]+650*d))<1e-6 and abs(og[3]-oy*d-(hg[3]-1250*d))<1e-6
photo=o.ReadAsArray(ox,oy,1450,1500);assert photo.shape==(1500,1450) and photo.dtype==np.uint8
enc=lambda v:base64.b64encode(v.tobytes()).decode()
m={'sources':{k:{'sha256':hashlib.sha256(getattr(a,k).read_bytes()).hexdigest(),'geotransform':list(ds.GetGeoTransform()),'wkt':ds.GetProjection(),'size':[ds.RasterXSize,ds.RasterYSize]} for k,ds in datasets.items()},'hrscWindow':[x0,y0,x1-x0,y1-y0],'photoWindow':[ox,oy,1450,1500],'hrscBase':base,'hrscValidCount':int(valid.sum()),'hrscRange':[int(z[valid].min()),int(z[valid].max())],'roundtripMaxMetres':float(np.max(np.hypot(rx-X,ry-Y))),'verticalCompatibility':'unverified; independent relative baselines','landmarkAccuracy':'not independently measured'}
out={'metadata':m,'width':z.shape[1],'height':z.shape[0],'heightData':enc(z.astype('<i2')),'x':enc(((PX-cx)/1000).astype('<f4')),'south':enc(((cy-PY)/1000).astype('<f4')),'valid':enc(valid.astype('u1')),'photo':enc(photo)}
a.output.write_text(json.dumps(out,separators=(',',':')))
print(json.dumps({k:v for k,v in m.items() if k!='sources'},indent=2))
