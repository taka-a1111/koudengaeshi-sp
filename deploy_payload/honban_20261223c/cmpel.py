# full と short のスマホ表示で、文字ごとの位置・見た目の差を探す。使い方：python3 cmpel.py 幅 開閉(0/1)
import re, difflib
from rehearse import *
# 書体の候補の並びは短くしてある（実機では先頭の Noto Sans JP・Noto Serif JP が読み込まれるので同じ）。この環境には Noto Sans JP がないので、比べるときだけ同じ並びに戻す
FONT = lambda x: x.replace('"Noto Sans JP","Hiragino Kaku Gothic ProN","游ゴシック","メイリオ",sans-serif', '"Noto Sans JP","ヒラギノ角ゴ ProN W3","Hiragino Kaku Gothic ProN","游ゴシック",YuGothic,"メイリオ",Meiryo,"MS PGothic",sans-serif').replace('"Noto Serif JP","Hiragino Mincho ProN","游明朝",serif', '"Noto Serif JP","游明朝",YuMincho,"Hiragino Mincho ProN",serif')
def sp(t, f):
    i = t.index('<div class="journal-cont">') + 26; j = t.index('<div class="state_r">', i); j = t.rindex('</div>', i, j)
    return t[:i] + '\n      <p> ' + FONT(open(f, encoding='utf-8').read()).strip() + ' </p>\n    ' + t[j:]
old = open('/tmp/p31.html', encoding='utf-8').read(); w = int(sys.argv[1]); o = int(sys.argv[2])
E = '''()=>{const o=[];const W=document.createTreeWalker(document.querySelector('.free.kgs'),NodeFilter.SHOW_TEXT);let n;while(n=W.nextNode()){const t=n.nodeValue.trim();const e=n.parentElement;if(!t||!e.offsetParent||['SCRIPT','STYLE'].includes(e.tagName))continue;const r=document.createRange();r.selectNodeContents(n);const b=r.getBoundingClientRect(),s=getComputedStyle(e);if(!b.height)continue;o.push([t.replace(/\\s+/g,' ').slice(0,26),Math.round(b.left*10)/10,Math.round((b.top+scrollY)*10)/10,Math.round(b.width*10)/10,Math.round(b.height*10)/10,s.fontSize,s.fontWeight,s.color,s.lineHeight])}
document.querySelectorAll('.free.kgs img,.free.kgs svg,.free.kgs button').forEach(e=>{if(!e.offsetParent&&!e.getBoundingClientRect().height)return;const b=e.getBoundingClientRect();o.push(['['+e.tagName+'] '+(e.src||'').split('/').pop(),Math.round(b.left*10)/10,Math.round((b.top+scrollY)*10)/10,Math.round(b.width*10)/10,Math.round(b.height*10)/10])});return o}'''
R = {}
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    for k in ('full', 'short'):
        c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=True, has_touch=True, ignore_https_errors=True, user_agent=UA); g = c.new_page(); g.on('pageerror', lambda e: print(k, str(e)[:150]))
        c.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'ec-optimizer')) else r.continue_()); c.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
        c.route(re.compile(r'/pic-labo/kg_(aisatsu|housho|washi)'), lambda r: r.fulfill(path='../../sp/img/' + INV[r.request.url.split('/')[-1].split('?')[0]]))
        H = sp(old, f'body_31_full.txt' if k == 'full' else 'body_31.txt'); u = B % 31 + f'?ce={k}{w}{o}'; c.route(u, lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H))
        g.goto(u, wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2500)
        if o: g.evaluate("document.querySelectorAll('.free.kgs dt,.free.kgs li button').forEach(e=>e.click())")
        for y in range(0, g.evaluate('document.body.scrollHeight'), 700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(40)
        g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(500); R[k] = g.evaluate(E); c.close()
    b.close()
a, z = R['full'], R['short']; print(len(a), len(z)); sm = difflib.SequenceMatcher(None, [x[0] for x in a], [x[0] for x in z], autojunk=False); dy = 0; n = 0
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag != 'equal': print(tag, a[i1:i2][:4], '→', z[j1:j2][:4]); continue
    for x, y in zip(a[i1:i2], z[j1:j2]):
        d = round(y[2] - x[2] - dy, 1)
        if abs(d) > .15 or x[1] != y[1] or x[3:] != y[3:]:
            n += 1
            if n < 40: print('差', d, x, '→', y[1:])
        dy = y[2] - x[2]
