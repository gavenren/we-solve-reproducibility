# Text audit (no compilation) of the Lean import closure of OAI.Combinatorics.CycleDecomposition.Main
# in github.com/openai/math at commit adc7f1241b42e322a6451854ab7e4b4c146bf78a.
import re,os,urllib.request,hashlib
base='https://raw.githubusercontent.com/openai/math/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/'
todo=['OAI.Combinatorics.CycleDecomposition.Main'];seen={}
while todo:
    m=todo.pop()
    if m in seen: continue
    s=urllib.request.urlopen(base+m.replace('.','/')+'.lean').read().decode(); seen[m]=s
    todo+= [i for i in re.findall(r'^import\s+(\S+)',s,re.M) if i.startswith('OAI')]
ext=sorted({i for s in seen.values() for i in re.findall(r'^import\s+(\S+)',s,re.M) if not i.startswith('OAI')})
bad=re.compile(r'\bsorry\b|^\s*axiom\b|\badmit\b|native_decide|implemented_by|@\[extern|\bunsafe\b|\bopaque\b',re.M)
print('files',len(seen),'lines',sum(s.count('\n') for s in seen.values()),'non-OAI imports',ext)
print('flagged tokens:',[(m,x) for m,s in seen.items() for x in bad.findall(s)])
for m in sorted(seen): print(hashlib.sha256(seen[m].encode()).hexdigest()[:16],m)
comp=urllib.request.urlopen(base+'ComparatorChallenges/CycleDecomposition.lean').read().decode()
def defs(s): return re.findall(r'def (?:CycleOrSingleEdge|EdgeDecomposition|MainStatement)[\s\S]*?(?=\n\n|\nend|\ntheorem)',s)
cd=set(re.sub(r'\s+',' ',d) for d in defs(comp))
ld=set(re.sub(r'\s+',' ',d) for s in seen.values() for d in defs(s))
print('comparator definitions found in the proof files verbatim (modulo whitespace):',cd<=ld, len(cd))
print('comparator statement ends with sorry (challenge form):','theorem erdos_gallai : MainStatement' in comp)
