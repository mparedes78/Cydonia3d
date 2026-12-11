from pathlib import Path
import base64, json, re, hashlib
import numpy as np
p=Path(__file__).resolve().parent
baseline=p/'Cydonia_English'/'baseline'/'solar'
a=np.load(baseline/'terrain_2m.npy',allow_pickle=False)
assert a.shape==(1500,1450) and np.isfinite(a).all()
raw=a.astype('<f4').tobytes()
text=(baseline/'horizons.txt').read_text(encoding='utf8')
assert re.search(r'Center geodetic\s*:\s*9\.46,\s*41\.084809',text)
rows=[[float(c[3]),float(c[4])] for line in text.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines() for c in [line.split(',')]]
assert len(rows)==297
s=(p/'visor_layers.template.html').read_text(encoding='utf8').replace('__EPHEMERIS__',json.dumps(rows)).replace('__DATA__',base64.b64encode(raw).decode())
(p/'visor_layers.html').write_text(s,encoding='utf8')
print('Terrain SHA-256:',hashlib.sha256(raw).hexdigest(),'; ephemeris samples:',len(rows))
