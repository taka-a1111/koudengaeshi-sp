# 各ページそのものの点検：直す前（今の本番）と直した後で、表示・開閉・#つきリンクが同じか。使い方：python3 entries.py
import sys; sys.path.insert(0, '.')
from lists import *
import base64
px = base64.b64decode('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'); HASH = {2: 'nouki', 206: 'manner3', 8: 'cart', 29: 'nosi4', 31: 'aisatsu2'}
def ent(t, b): i = t.index('<div class="journal-cont">') + 26; j = t.index('<div class="state_r">', i); j = t.rindex('</div>', i, j); return t[:i] + '\n      <p> ' + b + ' </p>\n    ' + t[j:]
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for n in SRC:
        U = f'https://koudengaesi-e-shop.net/hpgen/HPB/entries/{n}.html'; T = open(f'/tmp/e{n}.html', encoding='utf-8').read()
        for w in (336, 390, 412, 1280):
            S = {}
            for k, body in (('now', rd(SRC[n])), ('new', rd(f'body_{n}.txt'))):
                x = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); er = []
                x.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'ec-opt')) else r.continue_()); x.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
                H = ent(T, body); x.route(re.compile(re.escape(U)), lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H))
                g = x.new_page(); g.on('pageerror', lambda e: er.append(str(e)[:90])); g.goto(U + f'?v={k}{w}', wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2300); g.add_style_tag(content='.pagetop,#page-top,[class*=pagetop],[id*=pagetop]{visibility:hidden!important}')
                def shot(tag):
                    for y in range(0, g.evaluate('document.body.scrollHeight'), 800): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(40)
                    g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(600); f = f'{OUT}/e{n}_{w}_{k}_{tag}.png'; g.screenshot(path=f, full_page=True); return Image.open(f).convert('RGB')
                r = [shot('a')]
                if w == 390:   # 開閉の印を全部押した状態
                    r.append(g.evaluate("(()=>{const q=[...document.querySelectorAll('#Journal #kg button')].filter(e=>e.offsetParent&&e.hasAttribute('aria-expanded'));q.forEach(e=>e.click());return q.length})()")); r.append(shot('b'))
                g2 = x.new_page(); g2.goto(U + f'?h={k}{w}#{HASH[n]}', wait_until='load', timeout=90000); g2.wait_for_timeout(2000); r.append(g2.evaluate("i=>{const e=document.getElementById(i)||document.getElementsByName(i)[0];return e&&Math.round(e.getBoundingClientRect().top)}", HASH[n])); S[k] = (r, er); x.close()
            (A, ea), (B, eb) = S['now'], S['new']; o = []
            for u, v in zip(A, B): o.append(('画素の差', ImageChops.difference(u, v).getbbox() if u.size == v.size else (u.size, v.size)) if isinstance(u, Image.Image) else (u, v))
            print(n, w, o, ea, eb, flush=True)
    b.close()
