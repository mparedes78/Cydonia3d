from pathlib import Path
import re
p=Path(__file__).resolve().parent
old=(p/'visor_registered.html').read_text(encoding='utf8')
s=(p/'visor_science.template.html').read_text(encoding='utf8')
for token,pattern in [('__EPHEMERIS__',r'const ephemeris=(.*?);'),('__DATA__',r"const raw='([^']+)'"),('__REGISTERED__',r'const registered=(.*?); const ephemeris=')]:
    s=s.replace(token,re.search(pattern,old,re.S).group(1))
(p/'visor_science.html').write_text(s,encoding='utf8')
