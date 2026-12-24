# 一覧ページの点検：控え（orig＝改装前の本文）・今（now）・直した後（new）を、1ページずつ同じ一覧に入れて比べる。追加読み込みの分も差し替える。使い方：python3 lists.py
import os, re, subprocess, time, html, sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
from make import SRC
Image.MAX_IMAGE_PIXELS = None
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'; OUT = os.environ.get('OUT', '/tmp/lists'); os.makedirs(OUT, exist_ok=True)
rd = lambda f: open(f, encoding='utf-8').read().strip()
ORIG = {2: '../honban_20261224/before_2.txt', 206: '../honban_20261224/before_206.txt', 8: '../honban_20261223e/before_8.txt', 29: '../honban_20261223b/before_29.txt', 31: '../honban_20261223c/before_31.txt', 60: '../honban_20261222/before_60.html', 232: '../honban_20261222/before_232.html'}
NEXT = {3: ('../honban_20261225/before_3.txt', '../honban_20261225/body_3.txt'), 36: ('../honban_20261225/before_36.txt', '../honban_20261225/body_36.txt'), 7: ('../honban_20261225/before_7.txt', '../honban_20261225/body_7.txt')}
V = {'orig': {n: rd(f) for n, f in ORIG.items()}, 'new': {n: rd(f'body_{n}.txt') for n in SRC}}
V['orig'].update({n: rd(a) for n, (a, b) in NEXT.items()}); V['new'].update({n: rd(b) for n, (a, b) in NEXT.items()})
def splice(t, m):
    p = t.split('<article>')
    for i, a in enumerate(p[1:], 1):
        n = int(re.search(r'entries/(\d+)', a)[1])
        if n in m: x = a.index('<div class="journal-cont">'); y = a.index('<div class="state_l"', x); y = a.rindex('</div>', x, y); p[i] = a[:x] + '<div class="journal-cont">\n<p> ' + m[n] + ' </p>\n' + a[y:]
    return '<article>'.join(p)
def api(x, m):
    def f(d):
        n = int(re.search(r'<entry_id>(\d+)', d[0])[1]); return re.sub(r'<content>.*?</content>', lambda _: '<content>' + html.escape(m[n]) + '</content>', d[0], flags=re.S) if n in m else d[0]
    return re.sub(r'<diary>.*?</diary>', f, x, flags=re.S)
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
        for c in (1242, 1250):
            U = f'https://koudengaesi-e-shop.net/hpgen/HPB/categories/{c}.html'; T = subprocess.run(['curl', '-s', U], capture_output=True).stdout.decode('utf-8', 'replace')
            for w in (390, 1280):
                R = {}
                for k, m in V.items():
                    x = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = x.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:90]))
                    x.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'ec-opt', 'TRACKING')) else r.continue_())
                    x.route(re.compile(r'/pic-labo/kg_(pay|cashback|tesage)'), lambda r: r.fulfill(path='../honban_20261225/img/' + r.request.url.split('/')[-1].split('?')[0]))
                    H = splice(T, m); x.route(re.compile(re.escape(U)), lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H))
                    def ap(r):
                        z = subprocess.run(['curl', '-s', '-X', 'POST', '-H', 'Content-Type: text/xml; charset=UTF-8', '--data-binary', r.request.post_data, 'https://koudengaesi-e-shop.net/SHOP/api_owner_diary.php'], capture_output=True).stdout.decode('euc_jp', 'replace')
                        r.fulfill(status=200, headers={'content-type': 'text/xml; charset=UTF-8'}, body=api(z, m).replace('encoding="EUC-JP"', 'encoding="UTF-8"'))
                    x.route('**/api_owner_diary.php*', ap)
                    g.goto(U + f'?v={k}{w}', wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2500)
                    for i in range(80):
                        h = g.evaluate('document.documentElement.scrollHeight')
                        if g.evaluate('scrollY') + 905 >= h:
                            g.wait_for_timeout(2500)
                            if g.evaluate('document.documentElement.scrollHeight') == h: break
                        g.evaluate('scrollBy(0,1800)'); g.wait_for_timeout(150)
                    g.add_style_tag(content='.pagetop,#page-top,[class*=pagetop],[id*=pagetop]{visibility:hidden!important}'); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); f = f'{OUT}/{c}_{w}_{k}.png'; g.screenshot(path=f, full_page=True)
                    R[k] = g.evaluate("[...document.querySelectorAll('#JournalList article')].map(a=>[+a.querySelector('h2 a').getAttribute('href').match(/(\\d+)\\.html/)[1],Math.round(a.getBoundingClientRect().top+scrollY),a.offsetHeight,a.innerText.replace(/\\s+/g,''),a.querySelectorAll('style,.kgp-pc~.kgs').length])"); print(c, w, k, '記事', len(R[k]), er); x.close()
                A, B = [Image.open(f'{OUT}/{c}_{w}_{k}.png').convert('RGB') for k in ('orig', 'new')]
                for o, n in zip(R['orig'], R['new']):
                    q = [I.crop((0, r[1], w, r[1] + r[2])) for I, r in ((A, o), (B, n))]; d = ImageChops.difference(*q).getbbox() if o[2] == n[2] else '高さ'
                    if o[0] in V['new'] or o[0] in ORIG or d: print('  ', o[0], '高さ', o[2], n[2], '画素の差', d, '文章', '同じ' if o[3] == n[3] else '違う', '残った指定', n[4])
        b.close()
