import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LightSource
a=np.loadtxt('terrain.xyz')[:,2].reshape(180,140)[51:131,24:104]
z=a-np.percentile(a,10)
x=(np.arange(80)-40)*.05;y=(40-np.arange(80))*.05
X,Y=np.meshgrid(x,y)
fig=plt.figure(figsize=(11,6))
for j,az in enumerate([-70,110]):
 ax=fig.add_subplot(1,2,j+1,projection='3d')
 surf=ax.plot_surface(X,Y,z,cmap='terrain',rstride=1,cstride=1,linewidth=0,antialiased=True,vmin=z.min(),vmax=z.max())
 ax.set_box_aspect((4,4,np.ptp(z)/1000));ax.view_init(38,az)
 ax.set_xlabel('Este (km)');ax.set_ylabel('Norte (km)'); ax.set_zticks([]);ax.set_title(f'Vista {j+1}')
fig.subplots_adjust(left=.03,right=.87,top=.86,bottom=.03,wspace=.08)
cax=fig.add_axes([.90,.25,.018,.47]);fig.colorbar(surf,cax=cax,label='Altura relativa (m)')
fig.suptitle('Cydonia | Modelo estéreo real de Mars Express\n50 m/píxel · escala vertical real · sin textura fotográfica',fontsize=15)
fig.savefig('Cydonia_3D.png',dpi=150)
print(z.min(),z.max(),np.ptp(z))
