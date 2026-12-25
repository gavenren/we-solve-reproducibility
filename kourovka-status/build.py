import json, re, urllib.parse as up
d = json.load(open('hits.json')); arx = json.load(open('arx.json')); zen = json.load(open('zen.json'))
SKIP = {'16.60', '19.56'}
c = [k for k, v in d.items() if not v['arch'] and not v['known'] and v['sol'] and k not in SKIP]
def clean(s):
    s = re.sub(r'\s+', ' ', s).strip()
    s = re.sub(r'(https?:)\s*//\s*', r'\1//', s)
    # join URL fragments broken by spaces
    for _ in range(6):
        s = re.sub(r'(https?://\S*?[/._\-])\s+(?=[\w/])', r'\1', s)
    return s
NB = "Unsolved Problems in Group Theory. The Kourovka Notebook, 21st issue, eds. E. I. Khukhro and V. D. Mazurov, arXiv:1401.0300v52 (updated 14 December 2026)"
LLM = "Claude Opus 5.5 | version: claude-opus-5-5 | thinking: unknown | time: about 1 hour elapsed for the batch of Kourovka reports | role: compared the catalogue's Kourovka entries with the current Notebook, checked that each cited arXiv/Zenodo preprint exists and matches, wrote this report"
PEOPLE = "Gaven (@gavenren): requested contributions to We-Solve and authorized submission; no human mathematical verification is claimed."
out = {}
for k in c:
    v = d[k]; sol = clean(v['sol'])
    ans = sol.split('(')[0].strip().rstrip(',;:')
    w = ans.split()
    if len(w) > 12: ans = ' '.join(w[:12]) + ' …'
    cites = sol[len(sol.split('(')[0]):].strip(' ,;')
    recent = '2026' in sol or '2025' in sol
    conf = re.findall(r'AI solutions? confirmed by ([^:]+):', sol)
    checks = []
    for a in v['arx']:
        if a in arx:
            m = arx[a]; checks.append(f"arXiv:{a} exists: \"{m['title']}\" by {', '.join(m['authors'])}, first posted {m['published']}.")
    for z in v['zen']:
        if z in zen and 'title' in zen[z]:
            m = zen[z]; checks.append(f"Zenodo record {z} exists: \"{m['title']}\" by {'; '.join(m['creators'])}, dated {m['date']}.")
    if not checks:
        checks.append("I did not independently retrieve the cited source; this report rests on the Notebook editors' annotation.")
    prb = v['dir'].split('/')[-1]
    ai_line = (f"The Notebook records this as an AI-generated solution confirmed by {conf[0].strip()}. The Notebook's convention is that a problem marked ∗ is solved, while unconfirmed AI solutions are marked ♯ and treated as unsolved." if conf else
               "The Notebook marks the problem ∗, its symbol for a solved problem (unconfirmed AI solutions are marked ♯ instead and treated as unsolved).")
    scope = (f"Reports that Kourovka Notebook Problem {k}, catalogued here as open, is marked solved (∗) in the current Notebook ({NB}). "
             f"The Notebook's answer: \"{ans}\". This is a status update from the source the catalogue entry itself cites; no new mathematics is claimed.")
    writeup = (f"## Status in the current Notebook\nThe catalogue entry was imported with status open. In the current version of the 21st issue of the Kourovka Notebook (arXiv:1401.0300v52, updated 14 December 2026), Problem {k} carries the solved marker ∗, and the comment gives the answer **\"{ans}\"**, with the following citation(s), as given in the Notebook:\n\n{cites}\n\n{ai_line}\n\n"
               f"## What I checked\n- The catalogue statement for this problem does not mention the cited solution or its authors.\n- The Notebook entry is the same problem number and question as the catalogue entry.\n" + ''.join(f"- {x}\n" for x in checks) +
               f"- I did not re-verify the mathematics of the cited solution.\n\n## Suggested status\nSolved, per the Notebook editors' annotation and the cited source." + (" The cited work is recent, so the editors may wish to record the solution as reported rather than refereed." if recent else ""))
    refs = f"- {NB}, Problem {k} and its comment\n" + ''.join(f"- arXiv:{a} — {arx[a]['title']} ({', '.join(arx[a]['authors'])})\n" for a in v['arx'] if a in arx) + ''.join(f"- https://doi.org/{zen[z]['doi']} — {zen[z]['title']}\n" for z in v['zen'] if z in zen and 'doi' in zen[z])
    title = f"Attempt: {prb} — Literature report: Kourovka Problem {k} is marked solved in the December 2026 Notebook"
    url = 'https://github.com/We-Solve/research/issues/new?template=attempt.yml&' + up.urlencode({'title': title, 'problem': prb, 'llm_details': LLM, 'people': PEOPLE}, quote_via=up.quote)
    out[k] = dict(prb=prb, title=title, scope=scope, writeup=writeup, references=refs.strip(), url=url)
json.dump(out, open('/mnt/project-files/wesolve/kourovka/reports.json', 'w'), ensure_ascii=False, indent=1)
print(len(out))
for k in ['13.12', '4.13', '21.134']:
    print('=====', k); print(out[k]['scope']); print(out[k]['writeup']); print(out[k]['references'])
