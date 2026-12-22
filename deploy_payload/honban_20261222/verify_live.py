# 本番に出たページが材料どおりか、公開前との差がそこだけかを確かめる。使い方：python3 verify_live.py 60 [232]（/tmp/pNN.html に公開前のHTML）
import sys, re, html, difflib
from rehearse import live
nm = lambda s: html.unescape(s).replace('\r', '').replace('"//koude', '"https://koude')
for n in map(int, sys.argv[1:]):
    t = nm(live(n)); open(f'/tmp/live_{n}.html', 'w').write(t)
    for k in ('head', 'body'):
        w = nm(open(f'{k}_{n}.txt', encoding='utf-8').read()).strip(); print(n, k, '材料どおり' if w in t else '違いあり', len(w))
        if w not in t:
            i = t.find(w[:40]); g = t[i:i+len(w)+200]
            for a, b in zip(w.split('\n'), g.split('\n')):
                if a != b: print('  材料', a[:200], '\n  本番', b[:200]); break
    o = nm(open(f'/tmp/p{n}.html', encoding='utf-8').read())
    for k in ('head', 'body'): t = t.replace(nm(open(f'{k}_{n}.txt', encoding='utf-8').read()).strip(), '')
    d = [l for l in difflib.unified_diff(o.split('\n'), t.split('\n'), lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---') and l[1:].strip()]
    print(n, 'そのほかの差', len(d), '行（旧本文を含む）'); [print('   ', x[:150]) for x in d if x[0] == '+' or not re.search(r'houjintitle|<p>|<br|</div>|script|ua\.|location|m_choden|jiyuu|menu|<li|ul>|◇|完全自由文|PDF|◆|カード|}', x)][:12]
