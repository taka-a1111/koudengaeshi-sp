# 公開後：配信HTMLの本文が材料どおりか、公開前との差が本文だけか、計測タグが残っているか。使い方：python3 verify_live.py 2 206 …（公開前のHTMLは /tmp/pN.html）
import sys, re, html, difflib, subprocess, time
nm = lambda s: re.sub(r'(["\'=])(https?:)?//koude', r'\1https://koude', html.unescape(s).replace('\r', '')); f = lambda s: re.sub(r'\s+', '', s)
for n in map(int, sys.argv[1:]):
    t = subprocess.run(['curl', '-s', f'https://koudengaesi-e-shop.net/hpgen/HPB/entries/{n}.html?nc={time.time()}'], capture_output=True).stdout.decode('utf-8', 'replace'); o = open(f'/tmp/p{n}.html', encoding='utf-8').read()
    ga = [x.count('AW-1063854970') for x in (o, t)]; o, t = nm(o), nm(t); w = nm(open(f'body_{n}.txt', encoding='utf-8').read())
    cut = lambda x: (x[:x.index('<div class="journal-cont">')], x[x.index('<div class="journal-cont">'):x.index('<div class="state_r">')], x[x.index('<div class="state_r">'):]); a, b = cut(o), cut(t)
    d = [l for l in difflib.unified_diff((a[0] + a[2]).split('\n'), (b[0] + b[2]).split('\n'), lineterm='', n=0) if l[:1] in '+-' and l[:3] not in ('+++', '---') and l[1:].strip()]
    print(n, '本文は材料どおり' if f(w) in f(b[1]) else '本文に違い', '本文の外の差', len(d), [x[:120] for x in d[:4]], '計測タグ 前後', ga)
