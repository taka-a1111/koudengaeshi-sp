# 使い方：見本と本番の生HTMLがある作業フォルダで  python3 src/check_c.py [公開URLの土台]
import os,re,sys,subprocess,time,difflib
from bs4 import BeautifulSoup,Comment
from playwright.sync_api import sync_playwright
PAIR={'aisatsu6':None,'noshi3':'e29.html','oshiharai2':'e3.html'}; IMG='/home/claude/koudengaeshi-sp/sp/img/'
n=lambda x:re.sub(r'\s|　','',x)
def T(f):
    s=BeautifulSoup(open(f,encoding='utf-8').read(),'html.parser').select_one('.journal-cont')
    for c in s.find_all(string=lambda x:isinstance(x,Comment)): c.extract()
    for x in s.select('script,.kgs-sponly,.kgs-spec,.kgs-tb,.state_r'): x.extract()
    return s
for b,a in PAIR.items():
    if not a: continue
    A,B=T(a),T(b+'.html'); x,y=n(A.get_text()),n(B.get_text()); print(b,'本文',len(x),len(y))
    for o in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if o[0]!='equal': print('   ',o[0],repr(x[o[1]:o[2]]),'->',repr(y[o[3]:o[4]]),'| 前:',x[max(0,o[1]-12):o[1]])
    g=lambda s,q,k:{i.get(k).strip().split('/')[-1] for i in s.select(q) if i.get(k)}
    print('    なくなった画像',g(A,'img','src')-g(B,'img','src'),'なくなったリンク',g(A,'a[href]','href')-g(B,'a[href]','href'),'増えたリンク',g(B,'a[href]','href')-g(A,'a[href]','href'))
    ids={i.get('id') or i.get('name') for i in B.select('a[id],a[name]')}; print('    飛び先なし',[h for h in g(B,'a[href]','href') if h[0]=='#' and len(h)>1 and h[1:] not in ids])
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8767'; srv=None
if len(sys.argv)<2: srv=subprocess.Popen(['python3','-m','http.server','8767'],stdout=-3,stderr=-3); time.sleep(1)
ua="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
def local(r):
    f=IMG+r.request.url.split('/sp/img/')[1].split('?')[0]; r.fulfill(path=f) if os.path.exists(f) else r.continue_()
with sync_playwright() as p:
    B=p.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    for w in (336,360,390,412,504,1280):
        m=w<769; c=B.new_context(viewport={'width':w,'height':844},device_scale_factor=2 if m else 1,is_mobile=m,has_touch=m,ignore_https_errors=True,user_agent=ua if m else None)
        if srv: c.route(re.compile(r'vercel\.app/sp/img/'),local)
        for f in PAIR:
            g=c.new_page(); er=[]; tr=[]; g.on('pageerror',lambda e:er.append(str(e)[:90])); g.on('request',lambda r:tr.append(r.url[:70]) if any(k in r.url for k in('google-analytics','googletagmanager','yimg','ec-optimizer','TRACKING')) else None)
            g.goto(f'{BASE}/{f}.html?nc={w}',wait_until='domcontentloaded',timeout=90000); g.wait_for_timeout(2500)
            g.evaluate("document.querySelectorAll('.kgs-tg[aria-expanded=false]').forEach(b=>b.click())"); g.wait_for_timeout(200)
            h=g.evaluate('document.documentElement.scrollHeight')
            for yy in range(0,h,700): g.evaluate(f'scrollTo(0,{yy})'); g.wait_for_timeout(40)
            g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(900)
            r=g.evaluate('''()=>{const q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetHeight);const W=document.documentElement.clientWidth;const t=e=>!e.closest('.kgs-track');
             return {sw:document.documentElement.scrollWidth,broken:[...document.images].filter(i=>i.offsetWidth&&i.complete&&!i.naturalWidth).map(i=>i.src),
             small:q('.kgs #menu_left a,.kgs-up a,.kgs-fig,.kgs-tg,.kgs-wrap a').filter(e=>e.getBoundingClientRect().height<44).length,
             out:q('.kgs *').filter(t).filter(e=>e.getBoundingClientRect().right>W+1).length,
             clip:q('.kgs :is(td,th,li,p,h3,h4,.kgs-note)').filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className+e.textContent.slice(0,20)),
             note:q('.kgs-note').map(e=>getComputedStyle(e).backgroundColor)[0]}}''')
            print(w,f,h,r,er,tr); g.screenshot(path=f'z{w}_{f}.png',full_page=True)
            if w==390 and f=='noshi3':
                g.reload(wait_until='domcontentloaded'); g.wait_for_timeout(2000); v=lambda:g.evaluate("document.querySelector('.kgs-accb').offsetHeight>0")
                a=v(); g.locator('#menu_left a[href="#nosi6"]').tap(); g.wait_for_timeout(600); print('   備考 閉→目次から開く',a,v(),g.evaluate("document.getElementById('nosi6').getBoundingClientRect().top"))
            g.close()
    B.close()
if srv: srv.kill()
