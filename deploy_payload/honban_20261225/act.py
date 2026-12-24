# 動きの点検（目次・ページ内リンク・「ページトップへ」・他ページからの # つきリンク）。使い方：python3 act.py reh|live
from rehearse import *
MODE = sys.argv[1]; PG = (3, 36, 7); IDS = {3: ('manner1', 'manner2', 'manner3', 'manner4', 'manner5', 'manner6', 'paypay', 'amazonpay', 'rakutenpay'), 36: ('tesage1', 'tesage2', 'tesage3'), 7: ('cashback1', 'cashback2', 'cashback3')}
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    H = {n: splice(live(n), n) for n in PG} if MODE == 'reh' else {}
    TOP = "i=>{const e=document.getElementById(i);return e?[Math.round(e.getBoundingClientRect().top),!!e.closest('#kg')]:null}"
    def op(n, w, tag=''):
        c = b.new_context(viewport={'width': w, 'height': 800}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page(); g.er = []; g.on('pageerror', lambda e: g.er.append(str(e)[:90]))
        c.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'TRACKING', 'ec-optimizer')) else r.continue_()); u = B % n + f'?act={time.time()}'
        if H: c.route(re.compile(re.escape(u)), lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H[n])); c.route(re.compile(r'/pic-labo/kg_(pay|cashback|tesage)'), lambda r: r.fulfill(path=PIC(r.request.url)))
        g.goto(u + tag, wait_until='load', timeout=90000); g.wait_for_timeout(2500); return g
    for n in PG:
        for w in (336, 390):
            o = []
            for t in IDS[n]: g = op(n, w, '#' + t); o.append((t, g.evaluate(TOP, t), g.evaluate('Math.round(document.documentElement.scrollHeight-innerHeight-scrollY)'), g.er)); g.context.close()
            print(n, w, '# つきで開いた位置（上からの px、スマホ用の本文か、下の残り）', o)
            g = op(n, w); q = []; L = g.evaluate("[...document.querySelectorAll('#kg a[href^=\"#\"]')].map(a=>a.getAttribute('href'))")
            for i, h in enumerate(L):
                g.locator('#kg a[href^="#"]').nth(i).click(); g.wait_for_timeout(700); q.append((h, g.evaluate(TOP, h[1:])[0] if len(h) > 1 else ['scrollY', g.evaluate('scrollY')]))
            print(n, w, 'ページ内リンク', q, 'ページ名', repr(g.evaluate("document.querySelector('#Journal article>h2').innerText.trim()")), g.er)
            if w == 390: print(n, 'ほかのページへ', g.evaluate("[...document.querySelectorAll('#kg a[href^=http],#kg a[href^=\"/\"]')].map(a=>a.textContent.trim()+' '+a.href)"))
            g.context.close()
        g = op(n, 1280, '#' + IDS[n][1]); print(n, 1280, '#' + IDS[n][1], g.evaluate("i=>{const e=document.getElementById(i)||document.getElementsByName(i)[0];return e&&Math.round(e.getBoundingClientRect().top)}", IDS[n][1]), g.er); g.context.close()
    b.close()
