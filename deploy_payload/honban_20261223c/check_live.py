# 公開後の本番ページをそのまま開いて確かめる（PCは公開前の画面 {n}_1280_old.png と比べる）。使い方：python3 check_live.py 番号…
from rehearse import *
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for n in map(int, sys.argv[1:]):
        for w in (336, 360, 390, 412, 504, 1280):
            c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:80]))
            c.route('**/*', lambda r: r.abort() if any(k in r.request.url.replace('ajax.googleapis', '') for k in ('google', 'yimg', 'yahoo', 'ec-optimizer')) else r.continue_()); c.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
            for _ in range(6):
                try: g.goto(B % n + f'?nc={time.time()}', wait_until='domcontentloaded', timeout=90000)
                except Exception: pass
                if g.query_selector('#Journal .kgs'): break
                g.wait_for_timeout(8000)
            g.wait_for_timeout(2500)
            for y in range(0, g.evaluate('document.body.scrollHeight'), 700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(60)
            g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); r = g.evaluate(M); g.screenshot(path=f'{OUT}/{n}_{w}_live.png', full_page=True)
            print(n, w, {k: r[k] for k in ('h', 'ovf', 'out', 'broken', 'small', 'anc', 'trk', 'gap', 'ga', 'text')}, '紫', len(r['purple']), er, flush=True)
            if n == 29 and w == 390:
                o = []
                for k in range(1, 7): g.click(f'#kg #menu_left a[href="#nosi{k}"]'); g.wait_for_timeout(700); o.append(g.evaluate(f"document.getElementById('nosi{k}').getBoundingClientRect().top|0")); 
                q = []
                for i in range(3): g.locator('#kg .k-faq dt').nth(i).click(); g.wait_for_timeout(150); q.append(g.locator('#kg .k-faq dd').nth(i).is_visible()); g.locator('#kg .k-faq dt').nth(i).click(); q.append(g.locator('#kg .k-faq dd').nth(i).is_visible())
                print('  目次1〜6の飛び先', o, '備考 開→閉', q)
            c.close()
        a, d = [Image.open(f'{OUT}/{n}_1280_{t}.png').convert('RGB') for t in ('old', 'live')]; print(n, 'PC 公開前との画像の差', ImageChops.difference(a, d).getbbox() if a.size == d.size else (a.size, d.size), flush=True)
    b.close()
