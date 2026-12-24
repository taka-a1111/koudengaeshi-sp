# 一覧ページの見本 annai1 の点検（スマホ5幅とPC）。PCは /tmp/lists/1242_1280_orig.png（改装前の一覧）と比べる。使い方：python3 check_t.py
import os,re,subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops
Image.MAX_IMAGE_PIXELS=None
s=subprocess.Popen(['python3','-m','http.server','8771','-d','../../sp'],stdout=-3,stderr=-3); time.sleep(1)
ua='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    for w in (336,360,390,412,504,1280):
        g=b.new_context(viewport={'width':w,'height':844 if w<769 else 900},is_mobile=w<769,has_touch=w<769,ignore_https_errors=True,**({'user_agent':ua} if w<769 else {})).new_page(); er=[]; tr=[]; g.on('pageerror',lambda e:er.append(str(e)[:80])); g.on('request',lambda r:tr.append(r.url[:60]) if any(k in r.url for k in('google-analytics','googletagmanager','yimg','TRACKING','ec-opt')) else None)
        g.goto('http://127.0.0.1:8771/annai1.html',wait_until='domcontentloaded',timeout=90000); g.wait_for_timeout(2500)
        for y in range(0,g.evaluate('document.body.scrollHeight'),700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(40)
        g.add_style_tag(content='.pagetop,#page-top,[class*=pagetop],[id*=pagetop]{visibility:hidden!important}'); g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(600); g.screenshot(path=f'/tmp/an_{w}.png',full_page=True)
        print(w,g.evaluate("""()=>({h:document.documentElement.scrollHeight,ovf:document.documentElement.scrollWidth-innerWidth,kgv:document.querySelector('.kgv').offsetHeight,cards:[...document.querySelectorAll('.kgv-c')].map(e=>e.offsetHeight),clip:[...document.querySelectorAll('.kgv *')].filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!='inline').length,arts:[...document.querySelectorAll('#JournalList article')].map(a=>a.offsetHeight),broken:[...document.images].filter(i=>i.offsetParent&&i.complete&&!i.naturalWidth).map(i=>i.src.slice(-30)),gap:Math.round((document.querySelector('.kg-foot')||document.querySelector('footer')).getBoundingClientRect().top-document.querySelector('#bread-crumb').getBoundingClientRect().bottom)})"""),er,tr)
    b.close()
s.kill()
a,d=[Image.open(f).convert('RGB') for f in ('/tmp/lists/1242_1280_orig.png','/tmp/an_1280.png')]; print('PC',a.size,d.size,ImageChops.difference(a,d).getbbox() if a.size==d.size else '')
