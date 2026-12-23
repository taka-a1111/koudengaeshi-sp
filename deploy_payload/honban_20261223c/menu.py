# スマホの MENU を開いて閉じる。使い方：python3 menu.py reh|live 番号…
from rehearse import *
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for n in map(int, sys.argv[2:]):
        c = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, ignore_https_errors=True, user_agent=UA); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:80]))
        c.route('**/*', lambda r: r.abort() if any(s in r.request.url for s in ('google-analytics', 'googletagmanager', 'doubleclick', 'googleads', 'yimg', 'yahoo', 'TRACKING', 'ec-optimizer')) else r.continue_())
        c.route(re.compile(r'/pic-labo/kg_(aisatsu|housho|washi)'), lambda r: r.fulfill(path='../../sp/img/' + INV[r.request.url.split('/')[-1].split('?')[0]]))
        u = B % n + f'?m={time.time()}'
        if sys.argv[1] == 'reh': H = splice(live(n), n); c.route(u, lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H))
        g.goto(u, wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(3500)
        S = "()=>{const e=document.querySelector('#sub-column'),r=e.getBoundingClientRect(),s=getComputedStyle(e);return [Math.round(r.left),Math.round(r.width),s.visibility,s.clipPath]}"
        o = [g.evaluate(S)]; m = g.locator('text=MENU').first; m.click(); g.wait_for_timeout(1200); o.append(g.evaluate(S)); g.screenshot(path=f'{OUT}/menu_{sys.argv[1]}_{n}.png')
        g.touchscreen.tap(30, 500); g.wait_for_timeout(1200); o.append(g.evaluate(S)); print(n, sys.argv[1], '閉→開→閉', o, er); c.close()
    b.close()
