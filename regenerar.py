from pathlib import Path
import subprocess, base64, hashlib, urllib.request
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
subprocess.run(['gdal_translate','-srcwin','650','1250','1450','1500','-of','ENVI',str(source),str(p/'crop.bin')],check=True)
subprocess.run(['gdal_translate','-srcwin','650','1250','1450','1500','-co','COMPRESS=DEFLATE', '-co','PREDICTOR=3',str(source),str(p/'terrain_2m.tif')],check=True)
a=np.fromfile(p/'crop.bin',dtype='<f4').reshape(1500,1450)
assert np.all(np.isfinite(a)) and a.min()>-1e10
cmap=LinearSegmentedColormap.from_list('alt',['#165eb1','#25bc9c','#a9df50','#f4c478','#dc657e','#f8f4e8'])
norm=Normalize(a.min(),a.max());rgb=LightSource(azdeg=300,altdeg=25).shade(a,cmap=cmap,norm=norm,blend_mode='soft',dx=2.0034660371419,dy=2.0034660371419)
plt.imsave(p/'relieve_2m.png',rgb)
fig,ax=plt.subplots(figsize=(10,10),layout='constrained');ax.imshow(rgb);ax.axis('off')
ax.plot([70,319.6],[1420,1420],color='white',lw=4);ax.text(195,1400,'500 m',color='white',ha='center')
fig.colorbar(ScalarMappable(norm=norm,cmap=cmap),ax=ax,shrink=.8,label='Elevación (m) según datum del DTM')
ax.set_title('Cydonia | HiRISE – 2 m/píxel\nAltimetría real · iluminación 300° / 25°')
fig.savefig(p/'altimetria.png',dpi=180);plt.close(fig)
(p/'visor.html').write_text((p/'visor.template.html').read_text().replace('__DATA__',base64.b64encode(a.astype('<f4').tobytes()).decode()),encoding='utf8')
print(a.shape,a.min(),a.max())
