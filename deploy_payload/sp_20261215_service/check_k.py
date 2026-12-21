# 使い方：作業フォルダで python3 src/check_k.py [公開URLの土台]
import os,re,sys,subprocess,time
from bs4 import BeautifulSoup,Comment
from playwright.sync_api import sync_playwright
P=['tokucho5','cashback5']; IMG='/home/claude/koudengaeshi-sp/sp/img/'
n=lambda x:re.sub(r'\s|　','',x)
if len(sys.argv)<2:
    s=lambda f,q:BeautifulSoup(open(f,encoding='utf-8').read(),'html.parser').select_one(q)
    A=s('e231.html','.journal-cont'); B=s('tokucho5.html','.kgs>.kgs-pconly')
    for d in (A,B):
        for c in d.find_all(string=lambda x:isinstance(x,Comment)): c.extract()
        for x in d.select('script,.state_r'): x.extract()
    print('PC側は今の本文と同じ:',n(A.get_text())==n(B.get_text()))
    S=s('tokucho5.html','.kgs>.kgs-sponly'); print('ボタンの行き先',[(a.get_text(),a['href']) for a in S.select('a.kgx-go')])
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8768'; srv=None
if len(sys.argv)<2: srv=subprocess.Popen(['python3','-m','http.server','8768'],stdout=-3,stderr=-3); time.sleep(1)
ua="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
def local(r):
    f=IMG+r.request.url.split('/sp/img/')[1].split('?')[0]; r.fulfill(path=f) if os.path.exists(f) else r.continue_()
with sync_playwright() as pw:
    b=pw.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    for w in ((336,360,390,412,504,1280) if srv else (390,)):
        m=w<769; c=b.new_context(viewport={'width':w,'height':844},device_scale_factor=2 if m else 1,is_mobile=m,has_touch=m,ignore_https_errors=True,user_agent=ua if m else None)
        if srv: c.route(re.compile(r'(vercel\.app|127\.0\.0\.1:\d+)/(sp/)?img/'),lambda r:r.fulfill(path=IMG+r.request.url.split('/img/')[1].split('?')[0]) if os.path.exists(IMG+r.request.url.split('/img/')[1].split('?')[0]) else r.continue_())
        for f in P:
            g=c.new_page(); er=[]; tr=[]; g.on('pageerror',lambda e:er.append(str(e)[:90])); g.on('request',lambda r:tr.append(r.url[:70]) if any(k in r.url for k in('google-analytics','googletagmanager','yimg','ec-optimizer','TRACKING')) else None)
            g.goto(f'{BASE}/{f}.html?nc={int(time.time())}',wait_until='domcontentloaded',timeout=90000); g.wait_for_timeout(2500)
            h=g.evaluate('document.documentElement.scrollHeight')
            for y in range(0,h,700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(40)
            g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(900)
            r=g.evaluate('''()=>{const q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetHeight);const W=document.documentElement.clientWidth;
             return {build:(document.documentElement.outerHTML.match(/BUILD: ([^>]*?) -->/)||[])[1],sw:document.documentElement.scrollWidth,W,sp:q('.kgs-sponly').length,pc:q('.kgs-pconly').length,
             broken:[...document.images].filter(i=>i.offsetWidth&&i.complete&&!i.naturalWidth).map(i=>i.src.slice(-40)),
             small:q('.kgs #menu_left a,.kgs-up a,.kgx-go').filter(e=>W<769&&e.getBoundingClientRect().height<44).map(e=>e.textContent.trim().slice(0,12)),
             out:q('.kgs *').filter(e=>e.getBoundingClientRect().right>W+1).length,
             clip:q('.kgs-sponly :is(td,th,li,p,h3,h4,b,strong,span)').filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!='inline').map(e=>e.textContent.slice(0,20)),
             nojump:[...document.querySelectorAll('.kgs a[href^="#"]')].filter(a=>a.offsetHeight&&a.getAttribute('href').length>1&&!document.getElementById(a.getAttribute('href').slice(1))).map(a=>a.getAttribute('href'))}}''')
            print(w,f,h,r,er,tr); g.screenshot(path=f'z{w}_{f}.png',full_page=True); g.close()
    b.close()
if srv: srv.kill()
