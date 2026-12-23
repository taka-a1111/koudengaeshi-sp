# 縮めた body_N.txt と、点検済みの body_N_full.txt の表示を1画素ずつ比べる（スマホ7幅＋768・1280、備考の開閉）。使い方：python3 compare.py 番号 [幅…]
import re
from rehearse import *
# 書体の候補の並びは短くしてある（実機では先頭の Noto Sans JP・Noto Serif JP が読み込まれるので同じ）。この環境には Noto Sans JP がないので、比べるときだけ同じ並びに戻す
FONT = lambda x: x
def sp(t, f):
    i = t.index('<div class="journal-cont">') + 26; j = t.index('<div class="state_r">', i); j = t.rindex('</div>', i, j)
    return t[:i] + '\n      <p> ' + FONT(open(f, encoding='utf-8').read()).strip() + ' </p>\n    ' + t[j:]
N = int(sys.argv[1]); old = open(f'/tmp/p{N}.html', encoding='utf-8').read(); V = {'full': sp(old, f'body_{N}_full.txt'), 'short': sp(old, f'body_{N}.txt'), 'old': old}
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for w in map(int, sys.argv[2:] or (320, 336, 360, 375, 390, 412, 430, 504, 768, 1280)):
        for o in ((0, 1) if N == 206 and w in (336, 390) else (0,)):
            I = {}; X = {}
            for k in (('full', 'short') if w < 769 else ('old', 'short')):
                c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page()
                c.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'ec-optimizer')) else r.continue_()); c.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
                c.route(re.compile(r'/pic-labo/kg_(nagare|icon)'), lambda r: r.fulfill(path=PIC(r.request.url)))
                u = B % N + f'?cmp={k}{w}{o}'; c.route(u, (lambda H: (lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H)))(V[k]))
                g.goto(u, wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2200); g.add_style_tag(content='.pagetop,#page-top,[class*=pagetop],[id*=pagetop]{visibility:hidden!important}')
                if o: g.evaluate("document.querySelectorAll('.kgs dt').forEach(e=>e.click())")
                for y in range(0, g.evaluate('document.body.scrollHeight'), 700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(50)
                g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); f = f'{OUT}/c{N}_{k}_{w}_{o}.png'; g.screenshot(path=f, full_page=True); I[k] = Image.open(f).convert('RGB')
                X[k] = g.evaluate("document.querySelector('#Journal .journal-cont').innerText.replace(/\\s+/g,'').replace(/サービスについて$/,'')"); c.close()
            x, z = I.values(); d = ImageChops.difference(x, z) if x.size == z.size else None
            n = sum(1 for v in d.convert('L').tobytes() if v > 8) if d else ''
            print(w, '備考開' if o else '備考閉', x.size, z.size, 'はっきり違う画素', n, d.getbbox() if d else '高さが違う', '文字', '同じ' if len({*X.values()}) == 1 else [len(v) for v in X.values()], flush=True)
    b.close()
