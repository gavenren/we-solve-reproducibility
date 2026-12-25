"""Second batch: 15 problems starred in Notebook v52 whose We-Solve entries are open and were missed by build.py."""
import json, re, glob, sys
ROOT = sys.argv[1]          # We-Solve snapshot root
NB = json.load(open(sys.argv[2]))   # extracted Notebook entries
NB_REF = "Unsolved Problems in Group Theory. The Kourovka Notebook, 21st issue, eds. E. I. Khukhro and V. D. Mazurov, arXiv:1401.0300v52 (updated 14 December 2026)"
WP = "I did not open them (kourovkanotebookorg.wordpress.com is not reachable from my environment)"
checks = {
 '5.38': ["Zenodo record 22729301 exists: \"Eventual centrality and Hopficity of direct products of finitely generated soluble groups\" by Achyuth Jayadevan, dated 2026-09-12."],
 '9.47': ["Zenodo record 22838025 exists: \"Compact families of noncompact subgroups and clopen partial orders\" by Achyuth Jayadevan, dated 2026-09-19.", "The Kinyon–Urban documents are cited by the Notebook as an unverified AI solution; " + WP + "."],
 '13.42': ["The only cited sources are the Kinyon–Urban documents; " + WP + "."],
 '14.22': ["Zenodo record 22722075 exists: \"Failure of finite isolated generation for an irreducible centralizer over a polycyclic group\" by Achyuth Jayadevan, dated 2026-09-12.", "The Kinyon–Urban documents are cited by the Notebook as an unverified AI solution; " + WP + "."],
 '14.26': ["The only cited sources are the Kinyon–Urban documents; " + WP + "."],
 '15.92': ["The only cited sources are the Kinyon–Urban documents; " + WP + "."],
 '16.9': ["arXiv:2610.14536 exists: \"Twisted Equations and Palindrome Length\" by V. Diekert, A. E. Frid, S. Natterer, A. Thumm, first posted 2026-10-10.", "Zenodo record 22722079 exists: \"Palindromic length in free groups through reflection length and noncrossing matchings\" by Achyuth Jayadevan, dated 2026-09-12.", "arXiv:2609.17027 exists (J. Liao, 2026-09-15); the Notebook lists it as an unverified AI solution."],
 '16.20': ["The only cited sources are the Kinyon–Urban documents; " + WP + "."],
 '17.33': ["The only cited sources are the Kinyon–Urban documents; " + WP + "."],
 '17.34': ["Zenodo record 22752789 exists: \"Divisible subgroups as exact equalizers in torsion-free nilpotent groups\" by Achyuth Jayadevan, dated 2026-09-14."],
 '17.71': ["arXiv:2610.15360 exists: \"Regular automorphisms of periodic $p'$-groups need not be splitting\" by V. S. Atabekyan, first posted 2026-10-11."],
 '21.10': ["arXiv:2605.10402 exists: \"Every finite group admits a just finite presentation\" by Marc Lackenby, first posted 2026-05-11."],
 '21.32': ["arXiv:2602.18829 exists: \"On the decidability of the integrability of finite groups\" by S. Kalithasan and V. Z. Thomas, first posted 2026-02-21."],
 '21.75': ["arXiv:2610.04274 exists: \"Groups of Class Transpositions with Prescribed Prime Divisors of the Moduli\" by Alex Iskra, first posted 2026-10-03.", "The simplified solution by S. Kohl is on kourovkanotebookorg.wordpress.com; I did not open it (host not reachable from my environment)."],
 '21.115': ["arXiv:2609.09052 exists: \"On the complement of a union of cosets\" by Benjamin Sambale, first posted 2026-09-08. Its abstract states the bound $|G\\setminus U|\\ge|G|/2^n$ for left cosets and says it settles the Sambale–Tărnăuceanu conjecture. (The Notebook problem allows left or right cosets; the Notebook marks the full problem solved, and a right coset $Hg$ equals the left coset $g(g^{-1}Hg)$, so the two forms are the same.)", "The anonymous AI proof on unsolvedmath.com was not opened (host not reachable from my environment)."],
}
answers = {'5.38':'Yes, it is','9.47':'No, not every','13.42':'An example is produced','14.22':'This is not true in general','14.26':'Yes, it is','15.92':'Yes, it is true','16.9':'Yes, there is','16.20':'Yes, it can','17.33':'No, it cannot','17.34':'Yes, it is true','17.71':'No, not always','21.10':'Yes, it is true','21.32':'Yes, it is decidable, in nondeterministic quasi-polynomial time','21.75':'No, in fact, equality holds','21.115':'Yes, it is true'}
def comment(n):
    t = NB[n]
    i = [m.end() for m in re.finditer(r'\n\s*∗\s', t)][-1]
    c = re.sub(r'\s+', ' ', t[i:]).strip()
    c = re.sub(r'\s+\d+\s+\d+(st|nd|th|rd) Issue.*$|\s+\d+(st|nd|th|rd) Issue \(\d+\).*$|\s+New Problems.*$', '', c)
    c = re.sub(r'(https?:)\s*', r'\1', c); c = re.sub(r'/\s+(?=\S)', '/', c)
    c = re.sub(r'arxiv\.\s+org', 'arxiv.org', c); c = re.sub(r'(\d{4})\.\s+(\d{5})', r'\1.\2', c)
    for a, b in [('Jayade- van', 'Jayadevan'), ('Septem- ber', 'September'), ('Au- gust', 'August')]: c = c.replace(a, b)
    return c
recs = {}
for f in glob.glob(ROOT + '/problems/*/*/problem.yaml'):
    s = open(f, errors='replace').read()
    m = re.search(r'^title: Kourovka Notebook Problem (\d+\.\d+)\s*$', s, re.M)
    if m and m.group(1) in NB:
        st = open(f.replace('problem.yaml', 'statement.tex'), errors='replace').read()
        recs[m.group(1)] = (f.split('/')[-2], re.search(r'raw_status: (\S+)', s).group(1), bool(re.search(r'unverified', st, re.I)))
out = {}
for n in NB:
    prb, status, mentions_ai = recs[n]
    ans = answers[n]
    c = comment(n)
    assert c.startswith(ans), (n, c[:80])
    cat_line = ("- The catalogue statement records an unverified AI solution claim and keeps the status open. The current Notebook instead states that the AI solution was confirmed, naming the expert (see the comment quoted above), and marks the problem ∗." if mentions_ai
                else "- The catalogue statement for this problem does not mention the cited solution or its authors.")
    if n == '17.71':
        cat_line = "- The catalogue entry is labelled partially solved: part (a) was archived as solved and part (b) stayed open. The current Notebook now marks part (b) ∗ as well, so both parts are solved."
    title = f"Attempt: {prb} — Literature report: Kourovka Problem {n} is marked solved in the December 2026 Notebook"
    scope = (f"Reports that Kourovka Notebook Problem {n}, catalogued here as {status.replace('_',' ')}, is marked solved (∗) in the current Notebook ({NB_REF}). "
             f"The Notebook's answer: \"{ans}\". This is a status update from the source the catalogue entry itself cites; no new mathematics is claimed.")
    writeup = (f"## Status in the current Notebook\nThe catalogue entry was imported with status {status.replace('_',' ')}. In the current version of the 21st issue of the Kourovka Notebook (arXiv:1401.0300v52, updated 14 December 2026), Problem {n} carries the solved marker ∗. Its comment reads, as given in the Notebook:\n\n> {c}\n\n"
               "The Notebook marks the problem ∗, its symbol for a solved problem. Unconfirmed AI solutions are marked ♯ instead and treated as unsolved.\n\n" + ("Where the comment lists a solution as \"unverified\", that solution is not the basis of the ∗ mark; the confirmed or published solution named first is.\n\n" if "unverified" in c else "") +
               f"## What I checked\n{cat_line}\n- The Notebook entry is the same problem number and question as the catalogue entry.\n" + ''.join(f"- {x}\n" for x in checks[n]) +
               "- I did not re-verify the mathematics of the cited solution.\n\n## Suggested status\nSolved, per the Notebook editors' annotation and the cited source(s). The cited work is recent and mostly unrefereed preprints, so the editors may wish to record the solution as reported rather than refereed.")
    refs = f"- {NB_REF}, Problem {n} and its comment\n" + ''.join(f"- arXiv:{a}\n" for a in re.findall(r'arxiv\.org/abs/(\d{4}\.\d{5})', c)) + ''.join(f"- https://doi.org/10.5281/zenodo.{z}\n" for z in re.findall(r'zenodo\.org/records/(\d+)', c))
    conv = lambda t: re.sub(r'(?<![\$`])\$([^\$\n]+?)\$(?![\$`])', lambda m: '$`'+m.group(1)+'`$', t)
    out[n] = dict(prb=prb, title=title, scope=scope, writeup=conv(writeup), references=refs.strip(),
        llm_details='Claude Opus 5.5 | version: claude-opus-5-5 | thinking: unknown | time: about 30 minutes for this batch of 15 | role: compared the catalogue\'s Kourovka entries with the current Notebook, checked that each cited arXiv/Zenodo record exists and matches, wrote this report',
        people='Gaven (@gavenren): requested contributions to We-Solve and authorized submission; no human mathematical verification is claimed.')
json.dump(out, open('reports2.json', 'w'), ensure_ascii=False, indent=1)
print(len(out)); print(out['21.75']['writeup'][:900]); print(out['9.47']['writeup'][:1200])
