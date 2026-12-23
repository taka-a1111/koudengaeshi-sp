# 縮めた body_31.txt と、点検済みの body_31_full.txt の表示を1画素ずつ比べる（スマホ7幅＋768・1280、備考の開閉）。使い方：python3 compare.py
import re
from rehearse import *
# 書体の候補の並びは短くしてある（実機では先頭の Noto Sans JP・Noto Serif JP が読み込まれるので同じ）。この環境には Noto Sans JP がないので、比べるときだけ同じ並びに戻す
FONT = lambda x: x.replace('"Noto Sans JP","Hiragino Kaku Gothic ProN","游ゴシック","メイリオ",sans-serif', '"Noto Sans JP","ヒラギノ角ゴ ProN W3","Hiragino Kaku Gothic ProN","游ゴシック",YuGothic,"メイリオ",Meiryo,"MS PGothic",sans-serif').replace('"Noto Serif JP","Hiragino Mincho ProN","游明朝",serif', '"Noto Serif JP","游明朝",YuMincho,"Hiragino Mincho ProN",serif')
def sp(t, f):
    i = t.index('<div class="journal-cont">') + 26; j = t.index('<div class="state_r">', i); j = t.rindex('</div>', i, j)
    return t[:i] + '\n      <p> ' + FONT(open(f, encoding='utf-8').read()).strip() + ' </p>\n    ' + t[j:]
old = open('/tmp/p31.html', encoding='utf-8').read(); V = {'full': sp(old, 'body_31_full.txt'), 'short': sp(old, 'body_31.txt'), 'old': old}
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for w in map(int, sys.argv[1:] or (320, 336, 360, 375, 390, 412, 430, 504, 768, 1280)):
        for o in ((0, 1) if w < 769 else (0,)):
            I = {}; X = {}
            for k in (('full', 'short') if w < 769 else ('old', 'short')):
                c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page()
                c.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'ec-optimizer')) else r.continue_()); c.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
                c.route(re.compile(r'/pic-labo/kg_(aisatsu|housho|washi)'), lambda r: r.fulfill(path='../../sp/img/' + INV[r.request.url.split('/')[-1].split('?')[0]]))
                u = B % 31 + f'?cmp={k}{w}{o}'; c.route(u, (lambda H: (lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H)))(V[k]))
                g.goto(u, wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2200); g.add_style_tag(content='.pagetop,#page-top,[class*=pagetop],[id*=pagetop]{visibility:hidden!important}')
                if o: g.evaluate("document.querySelectorAll('.free.kgs dt,.free.kgs li button').forEach(e=>e.click());[...document.querySelectorAll('.free.kgs div')].find(e=>e.scrollWidth>e.clientWidth+9).scrollTo(9999,0)")
                for y in range(0, g.evaluate('document.body.scrollHeight'), 700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(50)
                g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); f = f'{OUT}/c_{k}_{w}_{o}.png'; g.screenshot(path=f, full_page=True); I[k] = Image.open(f).convert('RGB')
                X[k] = g.evaluate("document.querySelector('#Journal .journal-cont').innerText.replace(/\\s+/g,'')"); c.close()
            x, z = I.values(); d = ImageChops.difference(x, z) if x.size == z.size else None
            n = sum(1 for v in d.convert('L').tobytes() if v > 8) if d else ''
            print(w, '備考開' if o else '備考閉', x.size, z.size, 'はっきり違う画素', n, d.getbbox() if d else '高さが違う', '文字', '同じ' if len({*X.values()}) == 1 else [len(v) for v in X.values()], flush=True)
    b.close()
