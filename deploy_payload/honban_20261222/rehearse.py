# 本番のHTMLに head と本文を継いで、本番と同じURLで表示して確かめる（本番には書かない）。使い方：python3 rehearse.py
import os, re, json, subprocess, time
from playwright.sync_api import sync_playwright
OUT = '/tmp/reh'; os.makedirs(OUT, exist_ok=True)
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
B = 'https://koudengaesi-e-shop.net/hpgen/HPB/entries/%d.html'
OMOI = open('../../sp/img/jiyubun-omoi.jpg', 'rb').read()
def live(n):
    for _ in range(8):
        r = subprocess.run(['curl', '-s', '-A', UA, B % n + f'?nc={time.time()}'], capture_output=True).stdout.decode('utf-8')
        if '<div id="Journal">' in r: return r
        time.sleep(8)
    raise SystemExit('本番のHTMLが取れない')
def splice(t, n):
    i = t.index('<div class="journal-cont">') + len('<div class="journal-cont">'); j = t.index('<div class="state_r">', i); j = t.rindex('</div>', i, j)
    t = t[:i] + '\n      <p> ' + open(f'body_{n}.txt', encoding='utf-8').read().strip() + ' </p>\n    ' + t[j:]
    k = t.index('</head>'); return t[:k] + open(f'head_{n}.txt', encoding='utf-8').read() + t[k:]
M = '''()=>{const W=innerWidth,q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetParent!==null||getComputedStyle(e).position==='fixed'),r=e=>e.getBoundingClientRect();
return {h:document.body.scrollHeight,ovf:document.documentElement.scrollWidth-W,out:q('#Journal *').filter(e=>r(e).width&&(r(e).right>W+1||r(e).left<-1)&&!e.closest('.kgm-hero,article>h2')).length,
broken:[...document.images].filter(i=>i.offsetParent&&i.complete&&!i.naturalWidth).map(i=>i.src.split('/').pop()),small:W<769?q('#Journal .kgs a').filter(a=>r(a).height&&r(a).height<44).map(a=>a.textContent.trim().slice(0,12)):[],
anc:[...document.querySelectorAll('#Journal .kgs a[href^="#"]')].filter(a=>a.offsetParent&&!document.getElementById(a.getAttribute('href').slice(1))).length,
side:[...document.querySelectorAll('#contents #sub-column')].length,text:document.querySelector('#Journal .journal-cont').innerText.replace(/\\s+/g,'').length,
rest:['header','#header-inner','#sub-column','#footer-inner','footer'].map(s=>{const e=document.querySelector(s);return e?[s,Math.round(r(e).height)]:0})}}'''
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
        for n in (60, 232):
            old = live(n); new = splice(old, n); open(f'/tmp/reh/new_{n}.html', 'w').write(new)
            for w in (336, 360, 390, 412, 504, 1280):
                R = {}
                for tag, html in (('old', old), ('new', new)):
                    c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:90]))
                    c.route('**/*', lambda r: r.abort() if any(k in r.request.url for k in ('google', 'yimg', 'yahoo', 'TRACKING', 'ec-optimizer')) else r.continue_())
                    c.route('**/kg_jiyubun_omoi.jpg', lambda r: r.fulfill(status=200, headers={'content-type': 'image/jpeg'}, body=OMOI))
                    u = B % n + f'?reh={tag}{w}'; c.route(u, (lambda H: (lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H)))(html))
                    g.goto(u, wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2500)
                    for y in range(0, g.evaluate('document.body.scrollHeight'), 700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(70)
                    g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); R[tag] = g.evaluate(M); R[tag]['err'] = er
                    if w in (390, 1280): g.screenshot(path=f'{OUT}/{n}_{w}_{tag}.png', full_page=True)
                    if w == 1280: R[tag]['t'] = g.evaluate("document.querySelector('#Journal .journal-cont').innerText.replace(/\\s+/g,'')")
                    c.close()
                if w == 1280: print(n, w, 'PC本文', '同じ' if R['old'].pop('t') == R['new'].pop('t') else '違う')
                for tag in R: print(n, w, tag, json.dumps(R[tag], ensure_ascii=False))
        b.close()
