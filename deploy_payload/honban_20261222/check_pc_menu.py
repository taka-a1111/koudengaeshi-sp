import sys,os,time,json; sys.path.insert(0,'.'); sys.dont_write_bytecode=True
from rehearse import *
from PIL import Image, ImageChops
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY']},args=['--ignore-certificate-errors'])
    for n in (60,232):
        old=live(n,f'/tmp/p{n}.html')
        for tag,H in (('old',old),('new',splice(old,n))):
            for w in (390,1280):
                c=b.new_context(viewport={'width':w,'height':900},is_mobile=w<769,has_touch=w<769,ignore_https_errors=True,**({'user_agent':UA} if w<769 else {})); g=c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:90]))
                c.route('**/*',lambda r:r.abort() if any(k in r.request.url for k in('google-analytics','googletagmanager','googleads','doubleclick','yimg','yahoo','TRACKING','ec-optimizer')) else r.continue_())
                c.route('**/kg_jiyubun_omoi.jpg',lambda r:r.fulfill(status=200,headers={'content-type':'image/jpeg'},body=OMOI))
                u=B%n+f'?reh={tag}{w}b'; c.route(u,lambda r:r.fulfill(status=200,headers={'content-type':'text/html; charset=UTF-8'},body=H))
                g.goto(u,wait_until='domcontentloaded',timeout=90000); g.wait_for_timeout(3000)
                for y in range(0,g.evaluate('document.body.scrollHeight'),700): g.evaluate(f'scrollTo(0,{y})'); g.wait_for_timeout(70)
                g.evaluate('scrollTo(0,0)'); g.wait_for_timeout(700); g.screenshot(path=f'{OUT}/{n}_{w}_{tag}.png',full_page=True); o=''
                if w==390:
                    V="(()=>{const r=document.querySelector('#sub-column').getBoundingClientRect(),s=getComputedStyle(document.querySelector('#sub-column'));return [Math.round(r.left),Math.round(r.width),s.visibility,document.documentElement.scrollWidth]})()"
                    o=[g.evaluate(V)]; g.click('#kgMenuBtn'); g.wait_for_timeout(900); o.append(g.evaluate(V)); g.screenshot(path=f'{OUT}/{n}_menu_{tag}.png'); g.evaluate('toggleDisplaySidebar()'); g.wait_for_timeout(900); o.append(g.evaluate(V))
                    if n==232 and tag=='new': g.click('#Journal .kgs-sponly #menu_left li:nth-child(3) a'); g.wait_for_timeout(500); o.append(['目次3',g.evaluate("Math.round([...document.querySelectorAll('#jiyuu3')].pop().getBoundingClientRect().top)"),g.evaluate("document.querySelectorAll('#jiyuu3').length")])
                print(n,tag,w,'エラー',er,o); c.close()
        a,d=[Image.open(f'{OUT}/{n}_1280_{t}.png').convert('RGB') for t in('old','new')]; print(n,'PC画像の差',a.size,d.size,ImageChops.difference(a,d).getbbox() if a.size==d.size else '大きさ違い')
    b.close()
o=Image.new('RGB',(402*5,1500),'black')
for k,(f,y) in enumerate((('60_390_new',250),('60_390_new',1450),('232_390_new',250),('232_390_new',1750),('60_menu_new',0))):
    i=Image.open(f'{OUT}/{f}.png').convert('RGB'); o.paste(i.crop((0,y,390,min(y+1500,i.height))),(k*402,0))
o.save(OUT+'/s.png')
