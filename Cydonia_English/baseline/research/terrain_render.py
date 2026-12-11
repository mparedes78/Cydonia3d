import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource
a=np.loadtxt('terrain.xyz')[:,2].reshape(180,140)
a[a==-32768]=np.nan
# relative to median of crop; no vertical exaggeration
z=a-np.nanpercentile(a,10)
print(np.nanmin(z),np.nanmax(z),np.sum(~np.isfinite(z)))
x=(np.arange(140)-64)*50/1000;y=(91-np.arange(180))*50/1000
fig,axs=plt.subplots(2,3,figsize=(12,10),layout='constrained')
for ax,az in zip(axs.flat,[0,60,120,180,240,300]):
 ls=LightSource(azdeg=az,altdeg=25)
 shade=ls.hillshade(z,vert_exag=1,dx=50,dy=50)
 ax.imshow(shade,cmap='gray',vmin=0,vmax=1,extent=(x[0]-.025,x[-1]+.025,y[-1]-.025,y[0]+.025))
 ax.set_title(f'Sol: azimut {az}°, altura 25°');ax.set_xlabel('Este (km)');ax.set_ylabel('Norte (km)')
fig.suptitle('Cydonia | Mars Express HRSC H3253_0000_DT4 | 50 m/pixel\nIluminación simulada del relieve medido (sin textura fotográfica)',fontsize=15)
fig.savefig('Cydonia_iluminaciones.png',dpi=140)
fig=plt.figure(figsize=(12,8),layout='constrained')
X,Y=np.meshgrid(x,y)
for j,az in enumerate([ -55,125]):
 ax=fig.add_subplot(1,2,j+1,projection='3d')
 ax.plot_surface(X,Y,z/1000,cmap='terrain',rstride=1,cstride=1,linewidth=0,antialiased=True)
 ax.set_box_aspect((7,9,np.nanmax(z)/1000));ax.view_init(35,az);ax.set_xlabel('Este (km)');ax.set_ylabel('Norte (km)');ax.set_zlabel('Relieve relativo (km)')
fig.suptitle('Cydonia: reconstrucción 3D desde elevaciones estéreo reales\nHRSC 50 m/pixel | escala vertical no exagerada')
fig.savefig('Cydonia_3D.png',dpi=150)
