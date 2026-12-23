# 使い方：python3 check_p.py [公開URLの土台]（このフォルダで）。前の見本とPC表示が同じか、スマホの表示の不具合がないかを見る
import os,re,sys,subprocess,time,difflib
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
SP=os.path.abspath('../../sp'); OUT=os.environ.get('OUT','/tmp/kgp'); os.makedirs(OUT,exist_ok=True)
P={'oshiharai8':'oshiharai7','chumon8':'chumon7','nagare10':'nagare9','fukusu6':'fukusu5','faq6':'faq5','tokucho7':'tokucho6','tesage9':'tesage8','soryo9':'soryo8','jiyubun9':'jiyubun8','mochu7':'mochu6','tokuten8':'tokuten7','cashback9':'cashback8','point9':'point8','card6':'card5','houjin6':'houjin4','aisatsu11':'aisatsu10'}
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8768'; srv=None
if len(sys.argv)<2: srv=subprocess.Popen(['python3','-m','http.server','8768','-d',SP],stdout=-3,stderr=-3); time.sleep(1)
ua="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
TXT="(()=>{const j=document.querySelector('#Journal .journal-cont')||document.querySelector('#Journal');return j.innerText.replace(/[ \\t　]+/g,' ').split('\\n').map(x=>x.trim()).filter(Boolean)})()"
with sync_playwright() as pw:
    b=pw.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    txt={}
    for w in ((336,360,390,412,504,1280) if srv else (390,)):
        m=w<769; c=b.new_context(viewport={'width':w,'height':844},device_scale_factor=2 if m else 1,is_mobile=m,has_touch=m,ignore_https_errors=True,user_agent=ua if m else None)
        def img(r):
            f=SP+'/img/'+r.request.url.split('/img/')[1].split('?')[0]; r.fulfill(path=f) if os.path.exists(f) else r.continue_()
        c.route(re.compile(r'(vercel\.app|127\.0\.0\.1:\d+)/(sp/)?img/'),img)
        for f in [x for k,v in P.items() for x in ((k,v) if srv and w in (390,1280) else (k,))]:
            g=c.new_page(); er=[]; tr=[]; g.on('pageerror',lambda e:er.append(str(e)[:90])); g.on('request',lambda r:tr.append(r.url[:70]) if any(k in r.url for k in('google-analytics','googletagmanager','yimg','ec-optimizer','TRACKING')) else None)
            g.goto(f'{BASE}/{f}.html?nc={int(time.time())}',wait_until='domcontentloaded',timeout=90000); g.wait_for_timeout(1500)
            h=g.evaluate('document.documentElement.scrollHeight')
            for y in range(0,h,700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(40)
            g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700)
            txt[(w,f)]=g.evaluate(TXT)
            if f in P:
                r=g.evaluate('''()=>{const q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetHeight);const W=document.documentElement.clientWidth;
                 return {build:(document.documentElement.outerHTML.match(/BUILD: ([^>]*?) -->/)||[])[1],over:document.documentElement.scrollWidth-W,
                 heads:q('.kgs h3').filter(e=>W<769).filter(e=>{const s=getComputedStyle(e);return s.backgroundColor!='rgb(48, 50, 54)'||s.textAlign!='center'||s.boxShadow!='none'||e.scrollWidth>e.clientWidth+1}).map(e=>e.textContent.trim().slice(0,16)),
                 broken:[...document.images].filter(i=>i.offsetWidth&&i.complete&&!i.naturalWidth).map(i=>i.src.slice(-40)),
                 small:q('.kgs #menu_left a,.kgs-up a,.kgl-bt,.kgl-go,.kgl-ct a,.kgm-cd em,.kgs-acc h3').filter(e=>W<769&&e.getBoundingClientRect().height<44).map(e=>e.textContent.trim().slice(0,12)),
                 out:q('.kgs *').filter(e=>e.getBoundingClientRect().right>W+1).length,
                 purple:[...new Set(W>=769?[]:q('.kgs,.kgs *,[class*=kgr],[class*=kgr] *').flatMap(e=>[null,'::before','::after'].flatMap(p=>{const s=getComputedStyle(e,p);if(p&&(s.content==='none'||s.content==='normal'))return [];return ['color','backgroundColor','borderTopColor','borderLeftColor','borderBottomColor','borderRightColor','fill','stroke','outlineColor'].filter(k=>{if(k.startsWith('border')&&!parseFloat(s[k.replace('Color','Width')]))return false;if(k==='outlineColor'&&s.outlineStyle==='none')return false;const m=(s[k]||'').match(/[\\d.]+/g);if(!m||m.length<3||m[3]==='0')return false;const [r,g,b]=m.map(Number);return b>g+14&&r>g+6}).map(k=>k+' '+s[k]+' '+e.tagName+'.'+e.className)})))].slice(0,6),
                 clip:q('.kgs :is(td,th,li,p,h3,h4,b,strong,span,em,a,dt,dd)').filter(e=>e.scrollWidth>e.clientWidth+1&&getComputedStyle(e).display!='inline').map(e=>e.textContent.trim().slice(0,20)),
                 nojump:[...document.querySelectorAll('.kgs a[href^="#"]')].filter(a=>a.offsetHeight&&a.getAttribute('href').length>1&&!document.getElementById(a.getAttribute('href').slice(1))).map(a=>a.getAttribute('href'))}}''')
                print(w,f,h,{k:v for k,v in r.items() if v and k!='build' or k=='build' and not srv},er,tr); g.screenshot(path=f'{OUT}/{w}_{f}.png',full_page=True)
            g.close()
    if srv:
        for k,v in P.items():
            print('PC',k,'前の見本と同じ' if txt[(1280,k)]==txt[(1280,v)] else '違いあり')
            for l in difflib.unified_diff(txt[(390,v)],txt[(390,k)],lineterm='',n=0):
                if l[:1] in '+-' and l[:3] not in('+++','---'): print('  ',l)
    b.close()
if srv: srv.kill()
