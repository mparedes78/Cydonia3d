from pathlib import Path
p=Path(__file__).resolve().parent
import re
baseline=(p/'visor_layers.html').read_text(encoding='utf8')
s=(p/'visor_registered.template.html').read_text(encoding='utf8')
for token,pattern in [('__EPHEMERIS__',r'const ephemeris=(.*?);'),('__DATA__',r"const raw='([^']+)'")]:
    s=s.replace(token,re.search(pattern,baseline,re.S).group(1))
s=s.replace('__REGISTERED__',(p/'Cydonia_English/registration/registered.json').read_text())
(p/'visor_registered.html').write_text(s,encoding='utf8')
