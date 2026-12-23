# 動きの点検（2：目次・「ページトップへ」・#nouki などのリンク／206：目次・質問の開閉・答えの中のリンク）。使い方：python3 act.py reh|live
from rehearse import *
MODE = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    H = {n: splice(live(n), n) for n in (2, 206)} if MODE == 'reh' else {}
    TOP = "i=>{const e=document.getElementById(i);return [Math.round(e.getBoundingClientRect().top),!!e.closest('#kg')]}"
    def op(n, w, tag=''):
        c = b.new_context(viewport={'width': w, 'height': 800}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page(); g.er = []; g.on('pageerror', lambda e: g.er.append(str(e)[:90]))
        c.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'TRACKING', 'ec-optimizer')) else r.continue_()); u = B % n + f'?act={time.time()}'
        if H: c.route(re.compile(re.escape(u)), lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H[n])); c.route(re.compile(r'/pic-labo/kg_(nagare|icon)'), lambda r: r.fulfill(path=PIC(r.request.url)))
        g.goto(u + tag, wait_until='load', timeout=90000); g.wait_for_timeout(2500); return g
    T = "document.querySelector('#Journal article>h2').innerText.trim()"
    for w in (336, 390):
        for t in ('nouki', 'houhou', 'nagare', 'bangou', 'manner4'): g = op(2, w, '#' + t); print(2, w, '#' + t, g.evaluate(TOP, t), g.er); g.context.close()
        for n, m in ((2, (1, 2, 4)), (206, range(1, 8))):
            g = op(n, w); o = []
            for k in m:
                g.click(f'#kg #menu_left a[href="#manner{k}"]'); g.wait_for_timeout(600); o.append(g.evaluate(TOP, f'manner{k}')[0])
            g.locator('#kg .kgs-up a').first.click(); g.wait_for_timeout(700); print(n, w, '目次の飛び先', o, 'ページトップへ → 位置', g.evaluate('scrollY'), 'ページ名', repr(g.evaluate(T)))
            if n == 206:
                d = g.locator('#kg dl>dt'); q = []; N = d.count()
                for i in range(N):
                    v = "i=>{const t=document.querySelectorAll('#kg dl>dt')[i],d=t.nextElementSibling;return [d.offsetHeight>0,t.querySelector('.kgs-tg').getAttribute('aria-expanded')]}"
                    a = g.evaluate(v, i); d.nth(i).click(position={'x': 90, 'y': 20}); z = g.evaluate(v, i); d.nth(i).locator('.kgs-tg').click(); q.append((a, z, g.evaluate(v, i)))
                ok = [[False, 'false'], [True, 'true'], [False, 'false']]; print(n, w, '質問', N, '件、閉→開→閉が正しい', sum(list(x) == ok for x in q), '件', g.er)
            else: print(n, w, 'リンク', g.evaluate("[...document.querySelectorAll('#kg .kgm-cd a')].map(a=>a.getAttribute('href').split('entries/')[1])"), g.er)
            g.context.close()
    for n, t in ((2, 'nouki'), (206, 'manner3')): g = op(n, 1280, '#' + t); print(n, 1280, '#' + t, g.evaluate("i=>Math.round((document.getElementById(i)||document.getElementsByName(i)[0]).getBoundingClientRect().top)", t), 'ページ名', repr(g.evaluate(T)), '開閉の印', g.evaluate("document.querySelectorAll('.kgs-tg').length"), g.er); g.context.close()
    b.close()
