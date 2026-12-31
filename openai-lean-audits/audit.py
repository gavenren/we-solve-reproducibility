# Generic text audit (no compilation) of an openai/math Lean result at commit adc7f124.
# usage: python3 audit.py <lean file path under lean/> <ComparatorChallenges file name>
import re,sys,urllib.request,hashlib
C='adc7f1241b42e322a6451854ab7e4b4c146bf78a'
base=f'https://raw.githubusercontent.com/openai/math/{C}/lean/'
start=sys.argv[1].replace('/','.').removesuffix('.lean')
todo=[start];seen={}
while todo:
    m=todo.pop()
    if m in seen: continue
    s=urllib.request.urlopen(base+m.replace('.','/')+'.lean').read().decode(); seen[m]=s
    todo+=[i for i in re.findall(r'^import\s+(\S+)',s,re.M) if i.startswith('OAI')]
ext=sorted({i for s in seen.values() for i in re.findall(r'^import\s+(\S+)',s,re.M) if not i.startswith('OAI')})
bad=re.compile(r'\bsorry\b|^\s*axiom\b|\badmit\b|native_decide|implemented_by|@\[extern|\bunsafe\b|\bopaque\b',re.M)
print('root',start); print('files',len(seen),'lines',sum(s.count('\n') for s in seen.values()),'non-OAI imports',ext)
print('flagged tokens:',[(m,x) for m,s in seen.items() for x in bad.findall(s)])
comp=urllib.request.urlopen(base+'ComparatorChallenges/'+sys.argv[2]).read().decode()
print('---- comparator statement file ----'); print(comp)
blocks=re.findall(r'^(?:def|structure|abbrev|class|inductive|noncomputable def) [\s\S]*?(?=\n\s*\n|\Z)',comp,re.M)
norm=lambda x: re.sub(r'\s+',' ',x).strip()
alltxt=norm('\n'.join(seen.values()))
print('---- comparator definitions found verbatim in proof files:',[(b.split()[1] if b.split()[0]!='noncomputable' else b.split()[2], norm(b) in alltxt) for b in blocks])
for m in sorted(seen): print(hashlib.sha256(seen[m].encode()).hexdigest()[:16],m)
