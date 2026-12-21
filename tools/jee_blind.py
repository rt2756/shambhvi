"""Make the blind reviewer's question paper for a class 11-12 chapter: options shuffled, every answer removed.

    python3 tools/jee_blind.py class11/math/1.sets OUTDIR

Writes OUTDIR/<class>_<subject>_<ch>_questions.md and OUTDIR/keys/..._key.json (the test keys, opened only in phase 2)."""
import json, os, random, re, sys
rel, O = sys.argv[1], sys.argv[2]
cls, sub, name = rel.split("/")
tag = f"{cls}_{sub}_{name.split('.')[0]}"
n, t = f"content/{rel}.md", f"content/{cls}/{'tests' if sub == 'math' else sub + '-tests'}/{name}.json"
os.makedirs(f'{O}/keys', exist_ok=True)
if True:
    rnd=random.Random(7); out=[f'# {tag}: questions only\n\n## PART A: tests\n']; key=[]
    for ti,T in enumerate(json.load(open(t))['tests'],1):
        for qi,q in enumerate(T['q'],1):
            out.append(f'### T{ti} Q{qi}')
            if 'p' in q: out.append(f"PASSAGE for the next {q['pn']} questions: {q['p']}"+(f" [figure: {q['pimg']}]" if 'pimg' in q else ''))
            out.append(q['t']+(f" [figure: {q['img']}]" if 'img' in q else ''))
            if 'o' in q:
                o=list(range(len(q['o']))); rnd.shuffle(o)
                out+= [f"({'abcd'[i]}) {q['o'][x]}" for i,x in enumerate(o)]
                if 'm' in q: out.append('(tick EVERY correct option; may be one or more)')
                key.append((f'T{ti} Q{qi}',''.join('abcd'[i] for i,x in enumerate(o) if x<q.get('m',1))))
            else: out.append(f"NUMBER ANSWER, unit: {q.get('u','none')}"+(f", tolerance {q['tol']}" if 'tol' in q else '')); key.append((f'T{ti} Q{qi}',q['n']))
            out.append('')
    # notes: questions with every ANSWER block removed, only inside practice and exercise sections
    out.append('\n## PART B: practice questions and exercises from the notes\n')
    keep=False; skip=False
    for l in open(n).read().split('\n'):
        h=re.match(r'(#{2,4}) (.*)',l)
        if h:
            title=h[2].lower()
            if re.search(r'check yourself|exercises',title): keep=True; lvl=len(h[1])
            elif keep and len(h[1])<=lvl: keep=False
        if l.startswith('> [!ANSWER]'): skip=True; 
        elif skip and not l.startswith('>'): skip=False
        if keep and not skip: out.append(l)
    open(f'{O}/{tag}_questions.md','w').write(re.sub(r'\n{3,}','\n\n','\n'.join(out)))
    json.dump(key,open(f'{O}/keys/{tag}_key.json','w'))
    txt=open(f'{O}/{tag}_questions.md').read(); print(tag,len(txt.split()),'words; leaks:',txt.count('Answer:'))
