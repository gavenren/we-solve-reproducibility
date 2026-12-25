import re, json
L = open('k.txt').read().split('\n')
arch_start = next(i for i, l in enumerate(L) if l.strip() == 'Archive of solved problems')
cat = {l.split()[0]: l.split()[2] for l in open('cat.txt') if l.split()[1] == '0'}
pat = re.compile(r'^\s*(∗|♯)?\s*(\d+\.\d+)\.\s')
starts = []
for i, l in enumerate(L):
    m = pat.match(l)
    if m: starts.append((i, m.group(2), m.group(1) or '', i >= arch_start))
out = {}
for k, (i, num, mark, arch) in enumerate(starts):
    j = starts[k+1][0] if k+1 < len(starts) else len(L)
    if num not in cat: continue
    if not (mark == '∗' or arch): continue
    txt = '\n'.join(x for x in L[i:j] if not re.match(r'^\s*\d+\s*$', x) and 'Archive of solved problems' not in x and not re.match(r'^\s*\d+\s+(Archive|\d+(st|nd|rd|th) Issue)', x))
    out[num] = dict(dir=cat[num], arch=arch, text=txt.strip())
json.dump(out, open('hits.json', 'w'), ensure_ascii=False, indent=1)
print(len(out), sum(v['arch'] for v in out.values()))
