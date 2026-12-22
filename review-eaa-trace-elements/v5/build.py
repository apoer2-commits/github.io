"""Build 04_manuscript_v4_en.md from manuscript_src.md and refs.py.
Citations {A,B} are numbered by first appearance; adjacent numbers are compressed (e.g. [7-9])."""
import re, sys
sys.path.insert(0, '.')
from refs import REFS
src = open(sys.argv[1] if len(sys.argv)>1 else 'manuscript_src.md', encoding='utf-8').read()
order = []
def keys(m): return [k.strip() for k in m.group(1).split(',')]
for m in re.finditer(r'\{([A-Za-z][A-Za-z0-9,\s]*)\}', src):
    for k in keys(m):
        if k not in REFS: sys.exit(f'unknown key {k}')
        if k not in order: order.append(k)
num = {k: i + 1 for i, k in enumerate(order)}
def fmt(ns):
    ns = sorted(set(ns)); out = []; i = 0
    while i < len(ns):
        j = i
        while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1: j += 1
        out.append(f'{ns[i]}–{ns[j]}' if j - i >= 2 else ', '.join(map(str, ns[i:j + 1])))
        i = j + 1
    return '[' + ', '.join(out) + ']'
body = re.sub(r'\{([A-Za-z][A-Za-z0-9,\s]*)\}', lambda m: fmt([num[k] for k in keys(m)]), src)
reflist = '\n'.join(f'{num[k]}. {REFS[k]}' for k in order)
body = body.replace('## Appendix A.', '## References\n\n' + reflist + '\n\n## Appendix A.', 1)
open((sys.argv[2] if len(sys.argv)>2 else '../04_manuscript_v4_en.md'), 'w', encoding='utf-8').write(body)
unused = [k for k in REFS if k not in num]
ab = re.search(r'## Abstract\n\n(.*?)\n\n', src, re.S).group(1)
main = src.split('## Declarations')[0]
main = re.sub(r'<!--.*?-->', '', main, flags=re.S)
print('refs:', len(order), 'unused:', unused)
print('abstract words:', len(ab.split()))
print('main text words (title→conclusions, incl. tables):', len(main.split()))
print('要確認:', body.count('要確認'))
