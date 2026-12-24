# 公開後：本番の一覧2ページをそのまま開き、最後までスクロールして、改装前の本文を入れた一覧（lists.py の orig）と記事ごとに比べる
from lists import *
import json
ORIG_IDS = {2, 206, 8, 29, 31, 60, 232}
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for c in (1242, 1250):
        for w in (390, 1280):
            x = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = x.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:90]))
            x.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'ec-opt', 'TRACKING')) else r.continue_())
            g.goto(f'https://koudengaesi-e-shop.net/hpgen/HPB/categories/{c}.html?nc={time.time()}', wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2500)
            for i in range(80):
                h = g.evaluate('document.documentElement.scrollHeight')
                if g.evaluate('scrollY') + 905 >= h:
                    g.wait_for_timeout(2500)
                    if g.evaluate('document.documentElement.scrollHeight') == h: break
                g.evaluate('scrollBy(0,1800)'); g.wait_for_timeout(150)
            g.add_style_tag(content='.pagetop,#page-top,[class*=pagetop],[id*=pagetop]{visibility:hidden!important}'); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); f = f'{OUT}/{c}_{w}_live.png'; g.screenshot(path=f, full_page=True)
            R = g.evaluate("[...document.querySelectorAll('#JournalList article')].map(a=>[+a.querySelector('h2 a').getAttribute('href').match(/(\\d+)\\.html/)[1],Math.round(a.getBoundingClientRect().top+scrollY),a.offsetHeight,a.querySelectorAll('.kgp-pc~.kgs').length])"); x.close()
            A, B = Image.open(f'{OUT}/{c}_{w}_orig.png').convert('RGB'), Image.open(f).convert('RGB'); s = A.size == B.size
            print(c, w, '記事', len(R), '改装前の一覧と', '画素の差 %s' % (ImageChops.difference(A, B).getbbox(),) if s else ('大きさが違う', A.size, B.size), '二重', [r for r in R if r[3]], er, flush=True)
            if s and ImageChops.difference(A, B).getbbox():
                for r in R:
                    d = ImageChops.difference(A.crop((0, r[1], w, r[1] + r[2])), B.crop((0, r[1], w, r[1] + r[2]))).getbbox()
                    if d: print('   記事', r[0], d)
    b.close()
