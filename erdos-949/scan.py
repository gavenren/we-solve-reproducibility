"""Text-only audit of the Lean sources accompanying Neroli, Zenodo 25646991 (Erdős #949).
Usage: python3 -I scan.py <path to the Lean/ directory of OurGoldbachProofs/Our-Proof-Nero at c1ab04a5>
Nothing is compiled or executed; files are read as text."""
import sys, re, hashlib
from pathlib import Path
root = Path(sys.argv[1])
files = sorted(p for p in root.rglob('*.lean') if '.lake' not in p.parts)
print('lean files:', len(files), ' lines:', sum(len(p.read_text().splitlines()) for p in files))
pat = {'sorry': r'\bsorry\b', 'axiom decl': r'^\s*(private\s+)?axiom\s', 'admit tactic': r'^\s*admit\b',
       'native_decide': r'native_decide', 'implemented_by/extern': r'implemented_by|@\[extern',
       'unsafe': r'^\s*unsafe\s', 'opaque': r'^\s*opaque\s'}
for k, r in pat.items():
    hits = [(p.name, i+1) for p in files for i, l in enumerate(p.read_text().splitlines())
            if re.search(r, l) and not l.strip().startswith('--')]
    print(f'{k:22s}', len(hits), hits[:5])
log = (root/'build.log').read_text()
ax = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
print('axiom reports in build.log:', len(ax), ' distinct axiom sets:', sorted({a for _, a in ax}))
print('build.log tail:', log.strip().splitlines()[-1], '| replay.log tail:', (root/'replay.log').read_text().strip().splitlines()[-1])
for f in ['Sentence949.lean', 'Erdos949.lean']:
    print('sha256', f, hashlib.sha256((root/f).read_bytes()).hexdigest())
s = (root/'Sentence949.lean').read_text()
print(s[s.index('def avoidSumF'):s.index('theorem realize_avoid')])
