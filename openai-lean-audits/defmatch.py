# Re-fetch the OAI import closure of a root module and check that every top-level declaration block of a
# comparator challenge file appears (whitespace-normalised) in some proof file. Text check only; nothing is compiled.
import re,sys,urllib.request
C='adc7f1241b42e322a6451854ab7e4b4c146bf78a'
B=f'https://raw.githubusercontent.com/openai/math/{C}/lean/'
root,cmp=sys.argv[1],sys.argv[2]
get=lambda p:urllib.request.urlopen(B+p).read().decode()
todo=[root.replace('/','.').removesuffix('.lean')];seen={}
while todo:
    m=todo.pop()
    if m in seen or not m.startswith('OAI'): continue
    seen[m]=get(m.replace('.','/')+'.lean'); todo+=re.findall(r'^import\s+(\S+)',seen[m],re.M)
norm=lambda s:re.sub(r'\s+',' ',s).strip()
corpus=norm('\n'.join(seen.values()))
c=get('ComparatorChallenges/'+cmp)
blocks=re.split(r'\n(?=(?:@\[[^\n]*\]\s*)?(?:def|abbrev|structure|inductive|instance|theorem)\b)',c)
ok=bad=0
for b in blocks[1:]:
    b=re.split(r'\n\s*\n|\nend\b|\nsection\b|\nnamespace\b|\nvariable\b|\nopen\b|\nuniverse\b',b)[0]
    head=b.split('\n')[0][:90]
    if 'sorry' in b:  # the challenge theorem itself: compare the statement only
        st=norm(b.split(':= by')[0]); print('STATEMENT', 'FOUND' if st in corpus else 'MISSING', head); continue
    if norm(b) in corpus: ok+=1
    else: bad+=1; print('MISSING', head)
print('files',len(seen),'blocks found verbatim',ok,'missing',bad)
