# 使い方：作業フォルダで python3 src/check_d.py [公開URLの土台]
# 注文方法まわり：スマホ側の文章と今の本文の差、PC側が今の本文と同じか、表示の点検
import os,re,sys,subprocess,time,difflib
from bs4 import BeautifulSoup,Comment
from playwright.sync_api import sync_playwright
PAGES={'chumon':'e8.html','nagare':'e2.html','fukusu':'e224.html','noshi5':'e29.html','koe3':None}
IMG='/home/claude/koudengaeshi-sp/sp/img/'
n=lambda x:re.sub(r'\s|　','',x)
def body(f,sel):
    s=BeautifulSoup(open(f,encoding='utf-8').read(),'html.parser').select_one(sel)
    for c in s.find_all(string=lambda x:isinstance(x,Comment)): c.extract()
    for x in s.select('script,.state_r'): x.extract()
    return s
for p,src in PAGES.items():
    if not src or p=='noshi5': continue
    A=body(src,'.journal-cont'); P=body(p+'.html','.kgs>.kgs-pconly'); S=body(p+'.html','.kgs>.kgs-sponly')
    print(p,'PC側は今の本文と同じ:',n(A.get_text())==n(P.get_text()))
    if p=='chumon': continue
    x,y=n(A.get_text()),n(S.get_text()); print('  スマホ側の文字数',len(x),len(y))
    for o in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        if o[0]!='equal': print('   ',o[0],repr(x[o[1]:o[2]])[:80],'->',repr(y[o[3]:o[4]])[:80])
    g=lambda s:{i.get('href').split('/')[-1] for i in s.select('a[href]')}
    print('  なくなったリンク',g(A)-g(S),' 増えたリンク',g(S)-g(A))
BASE=sys.argv[1] if len(sys.argv)>1 else 'http://127.0.0.1:8768'; srv=None
if len(sys.argv)<2: srv=subprocess.Popen(['python3','-m','http.server','8768'],stdout=-3,stderr=-3); time.sleep(1)
ua="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
def local(r):
    f=IMG+r.request.url.split('/sp/img/')[1].split('?')[0]; r.fulfill(path=f) if os.path.exists(f) else r.continue_()
with sync_playwright() as pw:
    B=pw.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY'],'bypass':'127.0.0.1'},args=['--ignore-certificate-errors'])
    for w in (336,360,390,412,504,1280):
        m=w<769; c=B.new_context(viewport={'width':w,'height':844},device_scale_factor=2 if m else 1,is_mobile=m,has_touch=m,ignore_https_errors=True,user_agent=ua if m else None)
        if srv: c.route(re.compile(r'vercel\.app/sp/img/'),local)
        for f in PAGES:
            g=c.new_page(); er=[]; tr=[]; g.on('pageerror',lambda e:er.append(str(e)[:90])); g.on('request',lambda r:tr.append(r.url[:70]) if any(k in r.url for k in('google-analytics','googletagmanager','yimg','ec-optimizer','TRACKING')) else None)
            g.goto(f'{BASE}/{f}.html?nc={w}',wait_until='domcontentloaded',timeout=90000); g.wait_for_timeout(2500)
            g.evaluate("document.querySelectorAll('.kgs-tg[aria-expanded=false]').forEach(b=>b.click())"); g.wait_for_timeout(200)
            h=g.evaluate('document.documentElement.scrollHeight')
            for yy in range(0,h,700): g.evaluate(f'scrollTo(0,{yy})'); g.wait_for_timeout(40)
            g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(900)
            r=g.evaluate('''()=>{const q=s=>[...document.querySelectorAll(s)].filter(e=>e.offsetHeight);const W=document.documentElement.clientWidth;
             const ids=new Set([...document.querySelectorAll('[id],a[name]')].filter(e=>e.offsetParent!==null||e.closest('.kgs-sponly')).map(e=>e.id||e.name));
             return {sw:document.documentElement.scrollWidth,broken:[...document.images].filter(i=>i.offsetWidth&&i.complete&&!i.naturalWidth).map(i=>i.src.slice(-40)),
             small:q('.kgs #menu_left a,.kgs-up a,.kgs-fig,.kgs-tg,.kgs-wrap a,.kgs-btn,.kgs-mt,.kgs-contact a,.kgs-tel a').filter(e=>e.getBoundingClientRect().height<44).map(e=>e.className+':'+e.textContent.trim().slice(0,12)),
             out:q('.kgs *').filter(e=>!e.closest('.kgs-track')).filter(e=>e.getBoundingClientRect().right>W+1).length,
             clip:q('.kgs :is(td,th,li,p,h3,h4,.kgs-note,b)').filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className+e.textContent.slice(0,20)),
             nojump:[...document.querySelectorAll('.kgs a[href^="#"]')].filter(a=>a.offsetHeight&&a.getAttribute('href').length>1&&!document.getElementById(a.getAttribute('href').slice(1))&&!document.getElementsByName(a.getAttribute('href').slice(1)).length).map(a=>a.getAttribute('href'))}}''')
            print(w,f,h,r,er,tr); g.screenshot(path=f'z{w}_{f}.png',full_page=True); g.close()
    c=B.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,user_agent=ua)
    g=c.new_page(); g.goto(f'{BASE}/chumon.html#fax',wait_until='load'); g.wait_for_timeout(2500)
    print('chumon.html#fax で開いたときの位置', g.evaluate("[scrollY, document.getElementById('fax').getBoundingClientRect().top|0, document.getElementById('fax').closest('.kgs-sponly')!=null]"))
    B.close()
if srv: srv.kill()
