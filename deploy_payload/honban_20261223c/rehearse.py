# 本番のHTMLに材料を継いで、本番と同じURLで表示して確かめる（本番には書かない）。使い方：python3 rehearse.py [番号…]
import os, re, json, subprocess, time, base64, sys
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops
from build import IMG
OUT = os.environ.get('OUT', '/tmp/reh31'); os.makedirs(OUT, exist_ok=True); INV = {v: k for k, v in IMG.items()}
def PIC(u):   # 本番用の画像（img/ の原本から作ったもの）。なければ見本の画像
    f = u.split('/')[-1].split('?')[0]; return 'img/' + f if os.path.exists('img/' + f) else '../../sp/img/' + INV[f]
UA = 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
B = 'https://koudengaesi-e-shop.net/hpgen/HPB/entries/%d.html'; px = base64.b64decode('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7')
def live(n):
    for _ in range(8):
        r = subprocess.run(['curl', '-s', '-A', UA, B % n + f'?nc={time.time()}'], capture_output=True).stdout.decode('utf-8', 'replace')
        if '<div id="Journal">' in r: return r
        time.sleep(8)
    raise SystemExit('本番のHTMLが取れない')
def splice(t, n):
    i = t.index('<div class="journal-cont">') + len('<div class="journal-cont">'); j = t.index('<div class="state_r">', i); j = t.rindex('</div>', i, j)
    return t[:i] + '\n      <p> ' + open(os.environ.get('BODY', f'body_{n}.txt'), encoding='utf-8').read().strip() + ' </p>\n    ' + t[j:]
M = '''()=>{const W=innerWidth,q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetParent!==null),r=e=>e.getBoundingClientRect(),t=document.querySelector('#main-column>img[src*="/TRACKING/"]'),bc=document.querySelector('#bread-crumb'),ft=document.querySelector('.kg-foot')||document.querySelector('footer');
const pu=new Set();if(W<769)q('.kgs,.kgs *').forEach(e=>[null,'::before','::after'].forEach(p=>{const s=getComputedStyle(e,p);if(p&&(s.content==='none'||s.content==='normal'))return;['color','backgroundColor','borderTopColor','borderLeftColor','borderBottomColor','borderRightColor','fill','stroke'].forEach(k=>{if(k[0]==='b'&&k!=='backgroundColor'&&!parseFloat(s[k.replace('Color','Width')]))return;const m=(s[k]||'').match(/[\\\\d.]+/g);if(!m||m.length<3||m[3]==='0')return;const [a,g,b]=m.map(Number);if(b>g+14&&a>g+6)pu.add(k+s[k]+e.tagName+'.'+e.className)})}));
return {h:document.documentElement.scrollHeight,ovf:document.documentElement.scrollWidth-W,out:q('#Journal *').filter(e=>r(e).width&&(r(e).right>W+1||r(e).left<-1)&&!e.closest('.kgm-hero,article>h2,.kgs-main,.kgs-intro,.kgs-track,'+(window.__tr||'.k-tr'))).length,
broken:[...document.images].filter(i=>i.offsetParent&&i.complete&&!i.naturalWidth&&!/TRACKING/.test(i.src)).map(i=>i.src.split('/').pop()),small:W<769?q('#Journal .kgs a,#Journal .kgs button').filter(a=>r(a).height&&r(a).height<44&&getComputedStyle(a).display!=='inline').map(a=>a.textContent.trim().slice(0,12)):[],
anc:[...document.querySelectorAll('#Journal .kgs a[href^="#"]')].filter(a=>a.offsetParent&&a.getAttribute('href').length>1&&!document.getElementById(a.getAttribute('href').slice(1))).length,purple:[...pu].slice(0,5),trk:t&&[t.offsetWidth,t.offsetHeight],gap:bc&&ft&&Math.round(r(ft).top-r(bc).bottom),ga:document.documentElement.innerHTML.includes('AW-1063854970'),
text:document.querySelector('#Journal .journal-cont').innerText.replace(/\\\\s+/g,'').length}}'''.replace('\\\\', '\\')
if __name__ == '__main__':
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
        for n in map(int, sys.argv[1:] or (31,)):
            old = live(n); new = splice(old, n); open(f'{OUT}/old_{n}.html', 'w').write(old); open(f'{OUT}/new_{n}.html', 'w').write(new)
            for w in (336, 360, 390, 412, 504, 1280):
                R = {}
                for tag, html in (('old', old), ('new', new)):
                    c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page(); er = []; g.on('pageerror', lambda e: er.append(str(e)[:90]))
                    c.route('**/*', lambda r: r.abort() if any(k in r.request.url.replace('ajax.googleapis', '') for k in ('google', 'yimg', 'yahoo', 'ec-optimizer')) else r.continue_())
                    c.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
                    c.route(re.compile(r'/pic-labo/kg_(aisatsu|housho|washi)'), lambda r: r.fulfill(path=PIC(r.request.url)))
                    u = B % n + f'?reh={tag}{w}'; c.route(u, (lambda H: (lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H)))(html))
                    g.goto(u, wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(2500)
                    for y in range(0, g.evaluate('document.body.scrollHeight'), 700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(60)
                    g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); R[tag] = g.evaluate(M); R[tag]['err'] = er
                    if w in (336, 390, 1280): g.screenshot(path=f'{OUT}/{n}_{w}_{tag}.png', full_page=True)
                    if w == 1280: R[tag]['t'] = g.evaluate("document.querySelector('#Journal .journal-cont').innerText.replace(/\\s+/g,'')")
                    if w == 390 and tag == 'new' and 0:
                        g.click('#Journal .kgs #menu_left a[href="#nosi4"]'); g.wait_for_timeout(900); y = g.evaluate("(document.querySelector('a#nosi4').getBoundingClientRect().top)|0"); d = '#kg .k-faq dt'; o = []
                        for i in range(g.locator(d).count()): g.locator(d).nth(i).click(); g.wait_for_timeout(150); o.append(g.locator('#kg .k-faq dd').nth(i).is_visible())
                        print(n, '目次4の飛び先の位置', y, '備考を押して開いたか', o)
                    c.close()
                if w == 1280:
                    x, z = [Image.open(f'{OUT}/{n}_1280_{t}.png').convert('RGB') for t in ('old', 'new')]; a, d = R['old'].pop('t'), R['new'].pop('t')
                    print(n, 'PC本文', '同じ' if a == d else '違う', '画像の差', ImageChops.difference(x, z).getbbox() if x.size == z.size else (x.size, z.size))
                    if a != d: open(f'{OUT}/t_old.txt', 'w').write(a); open(f'{OUT}/t_new.txt', 'w').write(d)
                for tag in R: print(n, w, tag, json.dumps(R[tag], ensure_ascii=False)[:520])
        b.close()
