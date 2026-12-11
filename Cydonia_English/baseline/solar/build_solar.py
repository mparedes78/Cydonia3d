from pathlib import Path
import base64,json,re,numpy as np
p=Path(__file__).resolve().parent
text=(p/'horizons.txt').read_text(encoding='utf8')
assert re.search(r'Center geodetic\s*:\s*9\.46,\s*41\.084809',text)
rows=[]
for line in text.split('$$SOE')[1].split('$$EOE')[0].strip().splitlines():
 c=line.split(','); rows.append([float(c[3]),float(c[4])])
assert len(rows)==297
a=np.load(p/'terrain_2m.npy')
assert a.shape==(1500,1450) and np.isfinite(a).all()
s=(p/'visor.template.html').read_text(encoding='utf8').replace('__EPHEMERIS__',json.dumps(rows)).replace('__DATA__',base64.b64encode(a.astype('<f4').tobytes()).decode())
(p/'visor_solar.html').write_text(s,encoding='utf8')
print(len(rows), 'ephemeris samples; elevation range:',min(r[1] for r in rows),max(r[1] for r in rows))
