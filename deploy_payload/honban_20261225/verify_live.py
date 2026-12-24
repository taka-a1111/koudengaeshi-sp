# 公開後：配信HTMLの本文が材料どおりか、公開前との差が本文だけか、計測タグが残っているか。使い方：python3 verify_live.py 60（公開前のHTMLは /tmp/pNN.html）
import sys, re, html, difflib
from rehearse import live
nm = lambda s: re.sub(r'(["\'])//koude', r'\1https://koude', html.unescape(s).replace('\r', ''))
for n in map(int, sys.argv[1:]):
    t = live(n); open(f'/tmp/live_{n}.html', 'w').write(t); o = open(f'/tmp/p{n}.html', encoding='utf-8').read()
    ga = [x.count('AW-1063854970') for x in (o, t)]; t, o, w = nm(t), nm(o), nm(open(f'body_{n}.txt', encoding='utf-8').read()).strip()
    cut = lambda x: (x[:x.index('<div class="journal-cont">')], x[x.index('<div class="journal-cont">'):x.index('<div class="state_r">')], x[x.index('<div class="state_r">'):])
    a, b = cut(o), cut(t); f = lambda s: re.sub(r'\s+', '', s)
    d = [l for l in difflib.unified_diff((a[0]+a[2]).split('\n'), (b[0]+b[2]).split('\n'), lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---')]
    print(n, '本文は材料どおり' if f(w) in f(b[1]) else '本文に違い', '本文の外の差', len(d), '行', [x[:120] for x in d[:6]], '計測タグ 前後', ga)
    if f(w) not in f(b[1]):
        x, y = f(w), f(b[1]); i = y.find(x[:60]); k = next((j for j in range(min(len(x), len(y)-i)) if x[j] != y[i+j]), -1); print('  最初の違い', k, x[k-60:k+60], '|', y[i+k-60:i+k+60])
