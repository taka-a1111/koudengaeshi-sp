# 公開後の本番ページをそのまま開いて確かめる。使い方：python3 check_live.py
import json
from rehearse import *
from PIL import Image, ImageChops
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for n in (60, 232):
        for w in (336, 360, 390, 412, 504, 1280):
            c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:90]))
            c.route('**/*', lambda r: r.abort() if any(k in r.request.url for k in ('google-analytics', 'googletagmanager', 'googleads', 'doubleclick', 'yimg', 'yahoo', 'TRACKING', 'ec-optimizer')) else r.continue_())
            for _ in range(5):
                try: g.goto(B % n + f'?nc={time.time()}', wait_until='domcontentloaded', timeout=90000)
                except Exception: pass
                if g.query_selector('#Journal .kgs'): break
                g.wait_for_timeout(8000)
            g.wait_for_timeout(2500)
            for y in range(0, g.evaluate('document.body.scrollHeight'), 700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(70)
            g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); r = g.evaluate(M)
            print(n, w, {k: r[k] for k in ('h', 'ovf', 'out', 'small', 'anc', 'text')}, [x for x in r['broken'] if 'S=koude' not in x], er); g.screenshot(path=f'{OUT}/{n}_{w}_live.png', full_page=True); c.close()
        a, d = [Image.open(f'{OUT}/{n}_1280_{t}.png').convert('RGB') for t in ('old', 'live')]; print(n, 'PC 公開前との画像の差', ImageChops.difference(a, d).getbbox() if a.size == d.size else (a.size, d.size))
    b.close()
o = Image.new('RGB', (402 * 4, 1400), 'black')
for k, (f, y) in enumerate(((60, 0), (60, 1300), (232, 0), (232, 1500))): i = Image.open(f'{OUT}/{f}_390_live.png').convert('RGB'); o.paste(i.crop((0, y, 390, y + 1400)), (k * 402, 0))
o.save(OUT + '/live.png')
