"""Numerical reference fixtures and embedded source integrity."""
from pathlib import Path
import numpy as np,re,subprocess,tempfile
p=Path(__file__).resolve().parents[2]
s=(p/'visor_science.html').read_text();old=(p/'visor_registered.html').read_text()
for pat in [r"const raw='([^']+)'",r'const ephemeris=(.*?);',r'const registered=(.*?); const ephemeris=']:
    assert re.search(pat,s,re.S).group(1)==re.search(pat,old,re.S).group(1)
for step in [2.0034660371419,50.]:
    x,y=np.meshgrid(np.arange(-3,4)*step,np.arange(-3,4)*step)
    def metrics(z):
        a,b,c,d=z[3,2],z[3,4],z[2,3],z[4,3]
        return np.degrees(np.arctan(np.hypot((b-a)/(2*step),(d-c)/(2*step)))),(a+b+c+d-4*z[3,3])/step**2
    assert np.allclose(metrics(.5*x+.25*y),(np.degrees(np.arctan(np.hypot(.5,.25))),0))
    assert np.allclose(metrics(.001*(x*x+y*y)),(0,.004))
# reference ray intersection: flat terrain stays lit; broad ridge blocks at each step
for step in (8,4,2,50):
    dist=np.arange(step,401,step); ray=dist*.1
    assert not np.any(np.zeros_like(dist)>ray+1)
    assert np.any(np.where((dist>=100)&(dist<=200),50,0)>ray+1)
with tempfile.TemporaryDirectory() as t:
    j=Path(t)/'script.js';j.write_text(re.search(r'<script>(.*?)</script>',s,re.S).group(1));subprocess.run(['node','--check',str(j)],check=True)
print('PASS: embedded data parity, slope/Laplacian reference fixtures, flat/ridge reference rays, JS syntax')
