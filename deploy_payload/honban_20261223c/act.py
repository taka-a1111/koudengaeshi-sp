# 動きの点検：見本スライドの前後ボタン・目次の開閉と飛び先・備考の開閉・#付きURL。使い方：python3 act.py reh|live
from rehearse import *
MODE = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    H = splice(live(31), 31) if MODE == 'reh' else None
    for w in (336, 390):
        for tag in ('', '#aisatsu23'):
            c = b.new_context(viewport={'width': w, 'height': 800}, is_mobile=True, has_touch=True, ignore_https_errors=True, user_agent=UA); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:90]))
            c.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'TRACKING', 'ec-optimizer')) else r.continue_())
            u = B % 31 + f'?act={time.time()}'
            if H:
                c.route(re.compile(r'/pic-labo/kg_(aisatsu|housho|washi)'), lambda r: r.fulfill(path='../../sp/img/' + INV[r.request.url.split('/')[-1].split('?')[0]]))
                c.route(re.compile(re.escape(u)), lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H))
            g.goto(u + tag, wait_until='load', timeout=90000); g.wait_for_timeout(2500)
            if tag: print(w, tag, '見出しの位置', g.evaluate("(()=>{const e=document.getElementById('aisatsu23');return [Math.round(e.getBoundingClientRect().top),!!e.closest('#kg')]})()"), er); c.close(); continue
            nav = g.locator('#kg button[aria-label="次の画像"]'); pre = g.locator('#kg button[aria-label="前の画像"]'); lab = "document.querySelector('#kg button[aria-label=\"前の画像\"]').nextElementSibling.textContent"
            nav.scroll_into_view_if_needed(); g.wait_for_timeout(600); o = [g.evaluate(lab), pre.is_disabled(), nav.is_disabled()]
            nav.click(); g.wait_for_timeout(1200); o += [g.evaluate(lab), pre.is_disabled(), nav.is_disabled()]; pre.click(); g.wait_for_timeout(1200); o += [g.evaluate(lab), pre.is_disabled(), nav.is_disabled()]
            print(w, 'スライド', o)
            t = g.locator('#kg li button'); print(w, '目次のボタン', [t.nth(i).get_attribute('aria-label') for i in range(t.count())]); t.first.click(); s = g.locator('#kg li a[href="#aisatsu39"]'); v = s.is_visible(); s.click(); g.wait_for_timeout(900)
            print(w, '小項目が出たか', v, '（５）への位置', g.evaluate("Math.round(document.getElementById('aisatsu39').getBoundingClientRect().top)")); t.first.scroll_into_view_if_needed(); t.first.click(); print(w, '閉じたか', not s.is_visible())
            d = g.locator('#kg dt'); r = []
            for i in range(d.count()): d.nth(i).click(); g.wait_for_timeout(80); x = g.locator('#kg dd').nth(i).is_visible(); d.nth(i).click(); r.append((x, g.locator('#kg dd').nth(i).is_visible()))
            print(w, '備考（開・閉）', r, 'リンク切れ', g.evaluate("[...document.querySelectorAll('#kg a[href^=\"#\"]')].filter(a=>a.hash.length>1&&!document.getElementById(a.hash.slice(1))).length"), '画像', g.evaluate("[...document.querySelectorAll('#kg img')].length"), er); c.close()
    b.close()
