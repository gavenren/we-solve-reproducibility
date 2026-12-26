"""Build We-Solve attempt drafts for Hayman–Lingham problems whose own Update reports a solution."""
import json, re, glob, os, sys
sys.path.insert(0, os.path.dirname(__file__))
MOD = sys.argv[1] if len(sys.argv) > 1 else 'items'
ITEMS = __import__(MOD).ITEMS
R = '/home/user/we-solve/research/problems'
ids = {}
for f in glob.glob(R + '/*/prb_*/problem.yaml'):
    y = open(f).read()
    if 'Research Problems in Function Theory' not in y: continue
    m = re.search(r'Problem (\d+\.\d+)', y); d = os.path.dirname(f)
    if m and re.search(r'raw_status: open', y) and not (os.path.isdir(d + '/contributions') and os.listdir(d + '/contributions')):
        ids.setdefault(m.group(1), []).append(re.search(r'problem_id: (\S+)', y).group(1))
out = {}
for n, topic, verdict, ans, refs in ITEMS:
    assert len(ids.get(n, [])) == 1, (n, ids.get(n))
    pid = ids[n][0]
    title = f'Hayman Problem {n} ({topic}): {verdict}; status per Hayman–Lingham Update {n}'
    assert len(title) <= 256, (n, len(title))
    wr = (f"**Status.** The record is marked open, but Hayman–Lingham, *Research Problems in Function Theory* (arXiv:1809.07200v2), "
          f"which the record cites as its source, reports in **Update {n}** that the problem is settled.\n\n"
          f"**Answer.** {ans}\n\n"
          f"**Limits.** Literature report only. I checked that the record's question matches Hayman–Lingham's Problem {n} and took the "
          f"status and attributions from Update {n} and its bibliography; I did not re-read the primary papers listed below.")
    wr = wr.replace('\\n\\n', '\n\n')
    out['hay' + n.replace('.', '_')] = dict(
        prb=pid, title=title,
        scope=f'Literature/status report for Hayman–Lingham Problem {n}: the source book\'s own update records a solution, so the record can be marked resolved. No new mathematics' + (' beyond a small exact computation.' if n == '3.25' else '.'),
        writeup=wr,
        references='\n'.join(refs + ['W. K. Hayman, E. F. Lingham, Research Problems in Function Theory, arXiv:1809.07200v2, Problem and Update ' + n + '. https://arxiv.org/abs/1809.07200']),
        llm_details='Claude Opus 5.5 | version: claude-opus-5-5 | thinking: unknown | time: ~3 min per item | role: matched records to Hayman–Lingham updates, checked statements, wrote the report',
        people='Gaven (@gavenren): requested contributions to We-Solve and authorized submission; no human mathematical verification is claimed.')
    t = json.dumps(out['hay' + n.replace('.', '_')], ensure_ascii=False)
    assert '\\$' not in t and 'operatorname' not in t
json.dump(out, open(os.path.join(os.path.dirname(__file__), {'items':'reports.json','items2':'reports2.json'}.get(MOD, MOD.replace('items','reports')+'.json')), 'w'), ensure_ascii=False, indent=1)
for k, v in out.items(): print(k, v['prb'][:12], len(v['title']))
