import os,re,subprocess,difflib
from bs4 import BeautifulSoup,Comment
from playwright.sync_api import sync_playwright
def T(f,sel):
    s=BeautifulSoup(open(f,encoding='utf-8').read(),'html.parser').select_one(sel)
    for c in s.find_all(string=lambda x:isinstance(x,Comment)): c.extract()
    for x in s.select('script,.kgs-sponly,.state_r'): x.extract()
    return s
def n(x): return re.sub(r'\s|　','',x)
a,b=T('e3.html','.journal-cont'),T('oshiharai.html','.journal-cont'); x,y=n(a.get_text()),n(b.get_text()); print('本文',len(x),len(y))
for o in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
    if o[0]!='equal': print('  ',o[0],repr(x[o[1]:o[2]]),'->',repr(y[o[3]:o[4]]))
g=lambda s,q,k:{i.get(k).strip().split('/')[-1] for i in s.select(q) if i.get(k)}
print('なくなった画像',g(a,'img','src')-g(b,'img','src'),'リンク',g(a,'a[href]','href')-g(b,'a[href]','href'),'増',g(b,'a[href]','href')-g(a,'a[href]','href'))
ids={i.get('id') or i.get('name') for i in b.select('a[id],a[name]')}; print('飛び先なし',[h for h in g(b,'a[href]','href') if h[0]=='#' and len(h)>1 and h[1:] not in ids])
a,b=T('erl.html','#main-column'),T('koe.html','#main-column'); print('口コミ本文の一致',n(a.get_text())==n(b.get_text()))
srv=subprocess.Popen(['python3','-m','http.server','8766'],stdout=-3,stderr=-3)
import time,sys; time.sleep(1); BASE=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8766'
ua="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
with sync_playwright() as p:
    B=p.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    for w in (336,360,390,412,504,1280):
        m=w<769; c=B.new_context(viewport={'width':w,'height':844},device_scale_factor=2 if m else 1,is_mobile=m,has_touch=m,ignore_https_errors=True,user_agent=ua if m else None)
        for f in ('oshiharai','koe'):
            g=c.new_page(); er=[]; tr=[]; g.on('pageerror',lambda e:er.append(str(e)[:90])); g.on('request',lambda r:tr.append(r.url[:60]) if any(k in r.url for k in('google-analytics','googletagmanager','yimg','ec-optimizer')) else None)
            g.goto(f'{BASE}/{f}.html?nc={w}',wait_until='domcontentloaded',timeout=90000); g.wait_for_timeout(2500)
            h=g.evaluate('document.documentElement.scrollHeight')
            for yy in range(0,h,700): g.evaluate(f'scrollTo(0,{yy})'); g.wait_for_timeout(40)
            g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(900)
            r=g.evaluate('''()=>{const q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetHeight);const W=document.documentElement.clientWidth;
             return {sw:document.documentElement.scrollWidth,broken:[...document.images].filter(i=>i.offsetWidth&&i.complete&&!i.naturalWidth).length,
             small:q('.kgs #menu_left a,.kgs-up a,.kgs-fig,.kgr-pg a,.kgr-pg strong,.pageNav_top select').filter(e=>e.getBoundingClientRect().height<44).length,
             out:q('.kgs *,#main-column section.rating *,.kgr-sum *,.pageNav_top *').filter(e=>e.getBoundingClientRect().right>W+1).length}}''')
            print(w,f,h,r,er,tr); g.screenshot(path=f'y{w}_{f}.png',full_page=True)
            if w==390:
                if f=='oshiharai': g.locator('a[href="#manner4"]').tap(); g.wait_for_timeout(600); print('  移動',g.evaluate("document.getElementById('manner4').getBoundingClientRect().top"))
                else:
                    g.locator('.kgr-next').tap(); g.wait_for_timeout(500); print('  ページ送り',g.url[-20:],'見本のため' in g.inner_text('body'))
                g.evaluate('scrollTo(0,0)'); g.locator('#kgMenuBtn').tap(); g.wait_for_timeout(700); print('  MENU',g.evaluate("(()=>{const e=document.querySelector('#sub-column');return e?getComputedStyle(e).display+' '+e.getBoundingClientRect().left:null})()"))
            g.close()
    B.close()
srv.kill()
