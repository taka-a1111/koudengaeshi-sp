# 使い方：python3 src/check_e.py [公開URLの土台]  build_d.py の11ページの文章・画像・リンクの照合と表示の点検
import os,re,sys,subprocess,time
from bs4 import BeautifulSoup,Comment
from playwright.sync_api import sync_playwright
sys.path.insert(0,'src'); from build_d import OUT
n=lambda x:re.sub(r'\s|　','',x)
def body(f):
    s=BeautifulSoup(open(f,encoding='utf-8').read(),'html.parser').select_one('.journal-cont')
    for c in s.find_all(string=lambda x:isinstance(x,Comment)): c.extract()
    for x in s.select('script,.state_r'): x.extract()
    return s
for k,o in OUT.items():
    A,B=body(f'e{k}.html'),body(o+'.html'); g=lambda s,q,a:sorted(i.get(a).split('/')[-1] for i in s.select(q) if i.get(a))
    print(o,'文章一致',n(A.get_text())==n(B.get_text()),'画像一致',g(A,'img','src')==g(B,'img','src'),'リンク一致',g(A,'a[href]','href')==g(B,'a[href]','href'))
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8769'; srv=None
if len(sys.argv)<2: srv=subprocess.Popen(['python3','-m','http.server','8769'],stdout=-3,stderr=-3); time.sleep(1)
ua="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
with sync_playwright() as pw:
    B=pw.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    for w in (336,390,504,1280):
        m=w<769; c=B.new_context(viewport={'width':w,'height':844},device_scale_factor=2 if m else 1,is_mobile=m,has_touch=m,ignore_https_errors=True,user_agent=ua if m else None)
        for f in OUT.values():
            g=c.new_page(); er=[]; tr=[]; g.on('pageerror',lambda e:er.append(str(e)[:90])); g.on('request',lambda r:tr.append(r.url[:70]) if any(k in r.url for k in('google-analytics','googletagmanager','yimg','ec-optimizer','TRACKING')) else None)
            g.goto(f'{BASE}/{f}.html?nc={w}',wait_until='domcontentloaded',timeout=90000); g.wait_for_timeout(2200)
            h=g.evaluate('document.documentElement.scrollHeight')
            for yy in range(0,h,700): g.evaluate(f'scrollTo(0,{yy})'); g.wait_for_timeout(30)
            g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700)
            r=g.evaluate('''()=>{const q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetHeight);const W=document.documentElement.clientWidth;
             return {sw:document.documentElement.scrollWidth,broken:[...document.images].filter(i=>i.offsetWidth&&i.complete&&!i.naturalWidth).map(i=>i.src.slice(-40)),
             small:q('.kgs #menu_left a,.kgs-up a').filter(e=>e.getBoundingClientRect().height<44).length,
             out:q('.kgs *').filter(e=>e.getBoundingClientRect().right>W+1).map(e=>e.tagName+'.'+e.className).slice(0,4),
             nojump:[...document.querySelectorAll('.kgs a[href^="#"]')].filter(a=>a.offsetHeight&&a.getAttribute('href').length>1&&!document.getElementById(a.getAttribute('href').slice(1))&&!document.getElementsByName(a.getAttribute('href').slice(1)).length).map(a=>a.getAttribute('href'))}}''')
            print(w,f,h,r,er,tr); g.screenshot(path=f'z{w}_{f}.png',full_page=True); g.close()
    B.close()
if srv: srv.kill()
