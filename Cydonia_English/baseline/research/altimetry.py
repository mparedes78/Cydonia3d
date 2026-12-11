import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource,LinearSegmentedColormap,Normalize
from matplotlib.cm import ScalarMappable
a=np.fromfile('highterrain.bin',dtype='<f4').reshape(3157,3014)[1250:2750,650:2100].copy()
a[a<-1e10]=np.nan
cmap=LinearSegmentedColormap.from_list('alt',['#165eb1','#25bc9c','#a9df50','#f4c478','#dc657e','#f8f4e8'])
norm=Normalize(np.nanmin(a),np.nanmax(a))
ls=LightSource(azdeg=300,altdeg=25)
rgb=ls.shade(a,cmap=cmap,norm=norm,blend_mode='soft',dx=2.003466,dy=2.003466)
fig,ax=plt.subplots(figsize=(10,10),layout='constrained');ax.imshow(rgb);ax.axis('off')
ax.plot([70,319.6],[1420,1420],color='white',lw=4);ax.text(195,1400,'500 m',color='white',ha='center',fontsize=12)
fig.colorbar(ScalarMappable(norm=norm,cmap=cmap),ax=ax,shrink=.8,label='Elevación (m) según datum del DTM')
ax.set_title('Cydonia | Altimetría HiRISE a 2 m/píxel\nColor por elevación real · iluminación simulada 300° / 25°')
fig.savefig('Cydonia_HiRISE_altimetria.png',dpi=180)
