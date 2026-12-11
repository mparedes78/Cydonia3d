import numpy as np
from PIL import Image
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
a=np.fromfile('highterrain.bin',dtype='<f4').reshape(3157,3014)[1250:2750,650:2100].copy()
a[a<-1e10]=np.nan
p=np.asarray(Image.open('highphoto.png'))[1249:2749,649:2099]
z=a-np.nanmin(a)
ls=LightSource(azdeg=300,altdeg=25)
shade=ls.hillshade(z,dx=2.003466,dy=2.003466)
fig,axes=plt.subplots(1,2,figsize=(12,7),layout='constrained')
for ax,img,title in zip(axes,[p,shade],['Fotografía orbital HiRISE · ESP_080970_2210','Relieve calculado · DTM a 2 m/píxel']):
 ax.imshow(img,cmap='gray');ax.set_title(title,fontsize=12);ax.axis('off');ax.plot([70,320],[1420,1420],color='white',lw=4);ax.text(195,1400,'500 m',color='white',ha='center')
fig.suptitle('Cydonia: fotografía frente a topografía real | NASA/JPL-Caltech/UArizona\nRelieve: luz simulada desde NO (300°), elevación 25°',fontsize=14)
fig.savefig('Cydonia_HiRISE_comparacion.png',dpi=160)
plt.close(fig)
# render actual elevation mesh using same x/y scale, no exaggeration
step=5; zz=z[::step,::step]; yy,xx=np.mgrid[:zz.shape[0],:zz.shape[1]];xx=xx*step*2.003466;yy=-yy*step*2.003466
fig=plt.figure(figsize=(11,7),layout='constrained')
ax=fig.add_subplot(projection='3d')
ax.plot_surface(xx,yy,zz,facecolors=plt.cm.gray(ls.hillshade(zz,dx=step*2.003466,dy=step*2.003466)),rstride=1,cstride=1,shade=False,linewidth=0)
ax.set_box_aspect((2900,3000,np.nanmax(z)));ax.view_init(55,-75);ax.set_axis_off()
fig.suptitle('Cydonia · reconstrucción 3D a partir del DTM HiRISE\nMalla visualizada cada 10 m, sin exageración vertical ni textura fotográfica')
fig.savefig('Cydonia_HiRISE_3D.png',dpi=160)
