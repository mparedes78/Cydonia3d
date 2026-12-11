from pathlib import Path
import re, base64, hashlib, urllib.request, shutil, subprocess
import numpy as np
from matplotlib import pyplot as plt
from matplotlib.colors import LightSource, LinearSegmentedColormap, Normalize
from matplotlib.cm import ScalarMappable
p=Path(__file__).resolve().parent
name='DTEED_080970_2210_080535_2210_A01.IMG'
url='https://hirise-pds.lpl.arizona.edu/PDS/DTM/ESP/ORB_080900_080999/ESP_080970_2210_ESP_080535_2210/'+name
source=p/name
if not source.exists(): urllib.request.urlretrieve(url,source)
assert hashlib.sha256(source.read_bytes()).hexdigest()=='3d325768738dd54ea642cdc6339e67c0daeb9a3d73450f958bc21646f2c30a60'
# Leer la etiqueta PDS3 y la matriz binaria, sin GDAL.
with source.open('rb') as f:
    label=f.read(12056).decode('ascii',errors='replace')
    def field(key, pattern=r"[^\r\n]+"):
        m=re.search(r"^\s*"+re.escape(key)+r"\s*=\s*("+pattern+r")",label,re.M)
        if not m: raise ValueError("Campo PDS ausente: "+key)
        return m.group(1).strip()
    record_bytes=int(field('RECORD_BYTES',r'\d+'))
    image_record=int(field('^IMAGE',r'\d+'))
    rows=int(field('LINES',r'\d+'))
    cols=int(field('LINE_SAMPLES',r'\d+'))
    assert field('SAMPLE_TYPE')=='PC_REAL'
    assert int(field('SAMPLE_BITS',r'\d+'))==32
    assert float(field('OFFSET'))==0 and float(field('SCALING_FACTOR'))==1
    assert record_bytes==cols*4
    f.seek((image_record-1)*record_bytes)
    full=np.fromfile(f,dtype='<f4',count=rows*cols).reshape(rows,cols)
a=full[1250:2750,650:2100].copy()
np.save(p/'terrain_2m.npy',a)
# GeoTIFF optional; the original package already contains it.
if shutil.which('gdal_translate'):
    subprocess.run(['gdal_translate','-srcwin','650','1250','1450','1500','-co','COMPRESS=DEFLATE','-co','PREDICTOR=3',str(source),str(p/'terrain_2m.tif')],check=True)
else:
    print('GDAL no instalado: se conserva el GeoTIFF incluido; se genera NPY, PNG y HTML.')
assert np.all(np.isfinite(a)) and a.min()>-1e10
cmap=LinearSegmentedColormap.from_list('alt',['#165eb1','#25bc9c','#a9df50','#f4c478','#dc657e','#f8f4e8'])
norm=Normalize(a.min(),a.max());rgb=LightSource(azdeg=300,altdeg=25).shade(a,cmap=cmap,norm=norm,blend_mode='soft',dx=2.0034660371419,dy=2.0034660371419)
plt.imsave(p/'relieve_2m.png',rgb)
fig,ax=plt.subplots(figsize=(10,10),layout='constrained');ax.imshow(rgb);ax.axis('off')
ax.plot([70,319.6],[1420,1420],color='white',lw=4);ax.text(195,1400,'500 m',color='white',ha='center')
fig.colorbar(ScalarMappable(norm=norm,cmap=cmap),ax=ax,shrink=.8,label='Elevación (m) según datum del DTM')
ax.set_title('Cydonia | HiRISE – 2 m/píxel\nAltimetría real · iluminación 300° / 25°')
fig.savefig(p/'altimetria.png',dpi=180);plt.close(fig)
(p/'visor.html').write_text((p/'visor.template.html').read_text(encoding='utf8').replace('__DATA__',base64.b64encode(a.astype('<f4').tobytes()).decode()),encoding='utf8')
print(a.shape,a.min(),a.max())
