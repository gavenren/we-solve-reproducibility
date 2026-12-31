# Like audit.py, but also follows imports into the pinned non-Mathlib dependencies listed in openai/math lean/lake-manifest.json
# (fetched as text from raw.githubusercontent at the pinned revisions). Stops at Mathlib/Batteries/Aesop/Qq/Lean/Std.
import re,sys,json,urllib.request
C='adc7f1241b42e322a6451854ab7e4b4c146bf78a'
oai=f'https://raw.githubusercontent.com/openai/math/{C}/lean/'
man=json.loads(urllib.request.urlopen(oai+'lake-manifest.json').read())
repo={p['name'].strip('«»'):(p['url'].replace('https://github.com/','').removesuffix('.git'),p['rev']) for p in man['packages'] if p.get('url')}
# map top-level module prefix -> package (try common names)
pref={'PrimeNumberTheoremAnd':'PrimeNumberTheoremAnd','StrongPNT':'StrongPNT','AbsorptionCutoff':'AbsorptionCutoff','Carleson':'carleson','PrimeCert':'PrimeCert','LeanCert':'leancert'}
stopp=('Mathlib','Batteries','Aesop','Qq','Lean','Std','Init','Plausible','ProofWidgets','ImportGraph','LeanSearchClient','Architect')
def url(m):
    top=m.split('.')[0]
    if top=='OAI': return oai+m.replace('.','/')+'.lean'
    pk=pref.get(top)
    if not pk: return None
    r,rev=repo[pk]
    return f'https://raw.githubusercontent.com/{r}/{rev}/'+m.replace('.','/')+'.lean'
todo=[sys.argv[1].replace('/','.').removesuffix('.lean')];seen={};unres=set()
while todo:
    m=todo.pop()
    if m in seen or m.startswith(stopp): continue
    u=url(m)
    if not u: unres.add(m); continue
    try: s=urllib.request.urlopen(u).read().decode()
    except Exception as e: unres.add(m+' ('+str(e)+')'); continue
    seen[m]=s; todo+=re.findall(r'^import\s+(\S+)',s,re.M)
bad=re.compile(r'\bsorry\b|^\s*axiom\b|\badmit\b|native_decide|implemented_by|@\[extern|\bunsafe\b|\bopaque\b',re.M)
from collections import Counter
print('files',len(seen),Counter(m.split('.')[0] for m in seen),'lines',sum(s.count('\n') for s in seen.values()))
print('unresolved imports:',sorted(unres))
fl=[(m,x) for m,s in seen.items() for x in bad.findall(s)]
print('flagged tokens:',fl[:50],len(fl))
