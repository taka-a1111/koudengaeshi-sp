# 公開後：5ページをそのまま開き、修正前の画面（entries.py の now）と比べる。開閉を全部押した状態と、# つきリンクも見る
from lists import *
import base64
px = base64.b64decode('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'); HASH = {2: 'nouki', 206: 'manner3', 8: 'cart', 29: 'nosi4', 31: 'aisatsu2'}
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for n in SRC:
        U = f'https://koudengaesi-e-shop.net/hpgen/HPB/entries/{n}.html'
        for w in (336, 390, 1280):
            x = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); er = []
            x.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'ec-opt')) else r.continue_()); x.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
            g = x.new_page(); g.on('pageerror', lambda e: er.append(str(e)[:90])); g.goto(U + f'?nc={time.time()}', wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2300); g.add_style_tag(content='.pagetop,#page-top,[class*=pagetop],[id*=pagetop]{visibility:hidden!important}'); o = []
            def cmp(t):
                for y in range(0, g.evaluate('document.body.scrollHeight'), 800): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(40)
                g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(600); f = f'{OUT}/e{n}_{w}_live_{t}.png'; g.screenshot(path=f, full_page=True); A, B = Image.open(f'{OUT}/e{n}_{w}_now_{t}.png').convert('RGB'), Image.open(f).convert('RGB'); o.append(ImageChops.difference(A, B).getbbox() if A.size == B.size else (A.size, B.size))
            cmp('a')
            if w == 390: o.append(g.evaluate("(()=>{const q=[...document.querySelectorAll('#Journal #kg button')].filter(e=>e.offsetParent&&e.hasAttribute('aria-expanded'));q.forEach(e=>e.click());return q.length})()")); cmp('b')
            print(n, w, '画素の差・開閉の数・開いた状態の差', o, er, flush=True); x.close()
    b.close()
