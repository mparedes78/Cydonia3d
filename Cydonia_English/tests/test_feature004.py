"""Verify embedded scientific assets and isolation of display transforms."""
from pathlib import Path
import re, hashlib, base64, json, subprocess, tempfile
root=Path(__file__).resolve().parents[2]
old=(root/'Cydonia_English/baseline/solar/visor_solar.html').read_text(encoding='utf8')
new=(root/'visor_layers.html').read_text(encoding='utf8')
def capture(s,p): return re.search(p,s,re.S).group(1)
for p in [r"const raw='([^']+)'",r"const ephemeris=(.*?);"]:
    assert capture(old,p)==capture(new,p)
assert hashlib.sha256(base64.b64decode(capture(new,r"const raw='([^']+)'"))).hexdigest()=='bdfcaaf6ce0ef73cfcad2a34060108ea385e6cd7b2a2eae8b995a290e28d8917'
assert len(json.loads(capture(new,r"const ephemeris=(.*?);")))==297
vs=lambda s:capture(s,r'const vs=`(.*?)`;')
fs=lambda s:capture(s,r'const fs=`(.*?)`;')
assert vs(new).replace('aspect,displayOffset','aspect').replace('p+vec3(0.,displayOffset,0.)-eye','p-eye')==vs(old)
assert fs(new).replace('uniform float opacity;','').replace('vec4(base*light,opacity)','vec4(base*light,1.)')==fs(old)
assert new.count('g.createBuffer()')==2
assert 'l.offset/1000' in new
with tempfile.TemporaryDirectory() as d:
    js=Path(d)/'syntax.js';js.write_text(capture(new,r'<script>(.*?)</script>'),encoding='utf8')
    subprocess.run(['node','--check',str(js)],check=True)
print('PASS: exact terrain and ephemeris parity, shader isolation, shared buffers, JavaScript syntax')
