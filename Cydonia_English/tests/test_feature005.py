from pathlib import Path
import json,base64,re,hashlib,subprocess,tempfile
import numpy as np
p=Path(__file__).resolve().parents[2]
r=json.loads((p/'Cydonia_English/registration/registered.json').read_text())
m=r['metadata']
d=lambda k,t:np.frombuffer(base64.b64decode(r[k]),dtype=t)
v=d('valid','u1').astype(bool);z=d('heightData','<i2')
assert v.sum()==3474 and (z[v].min(),z[v].max())==(-12246,-11860)
assert len(d('photo','u1'))==1450*1500
assert m['roundtripMaxMetres']<1e-6 and m['photoWindow']==[649,1249,1450,1500]
assert (abs(d('x','<f4')[v])<=1.453).all() and (abs(d('south','<f4')[v])<=1.503).all()
s=(p/'visor_registered.html').read_text();old=(p/'visor_layers.html').read_text()
for pat in [r"const raw='([^']+)'",r'const ephemeris=(.*?);']:
 assert re.search(pat,s).group(1)==re.search(pat,old).group(1)
with tempfile.TemporaryDirectory() as t:
 j=Path(t)/'script.js';j.write_text(re.search(r'<script>(.*?)</script>',s,re.S).group(1));subprocess.run(['node','--check',str(j)],check=True)
print('PASS: native HRSC samples, coverage, photo registration, baseline parity, syntax')
