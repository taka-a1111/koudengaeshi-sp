import os,re,base64
os.environ.setdefault('PLAYWRIGHT_BROWSERS_PATH','/opt/pw-browsers')
from playwright.sync_api import sync_playwright
import subprocess
from PIL import Image, ImageChops
px=base64.b64decode('R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7')
UA='Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'
OLD='html.kg-free #main-column:has(.kgs){display:flex;flex-direction:column}'
ADD=re.search(r"ADD='''(.*?)'''",open('build.py',encoding='utf-8').read(),re.S).group(1)
O='/home/claude/w/'
with sync_playwright() as p:
    b=p.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY']},args=['--ignore-certificate-errors'])
    for n in (60,232):
        U=f'https://koudengaesi-e-shop.net/hpgen/HPB/entries/{n}.html'
        for w in (336,360,390,412,504,1280):
            for v in ('old','new'):
                m=w<769
                live=subprocess.run(['curl','-s','-A',UA if m else 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/126 Safari/537.36',U],capture_output=True).stdout.decode('utf-8','replace')
                assert live.count(OLD)==1,(n,w,len(live),live.count(OLD))
                h=live.replace(OLD,OLD+ADD) if v=='new' else live
                kw=dict(user_agent=UA) if m else {}
                g=b.new_context(viewport={'width':w,'height':844},is_mobile=m,has_touch=m,ignore_https_errors=True,**kw).new_page()
                err=[];g.on('pageerror',lambda e:err.append(str(e)[:80]))
                def r(x,_q=None,*,h=h):
                    u=x.request.url
                    if x.request.resource_type=='document' and u.startswith(U): x.fulfill(status=200,headers={'content-type':'text/html; charset=UTF-8'},body=h)
                    elif any(k in u for k in ('google','yahoo','yimg','doubleclick')): x.abort()
                    elif 'TRACKING' in u: x.fulfill(status=200,content_type='image/gif',body=px)
                    else: x.continue_()
                g.route('**/*',r); g.goto(U,wait_until='load',timeout=60000); g.wait_for_timeout(1500)
                q=g.evaluate('''()=>{const B=s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [Math.round(r.top),Math.round(r.bottom)]};const t=document.querySelector('#main-column>img[src*="/TRACKING/"]');return {H:document.documentElement.scrollHeight,ovf:document.documentElement.scrollWidth-innerWidth,free:B('.free.kgs'),state:B('.state_r'),bc:B('#bread-crumb'),contents:B('#contents'),foot:B('.kg-foot')||B('footer'),trk:t&&[t.offsetWidth,t.offsetHeight,t.complete,t.naturalWidth]}}''')
                print(n,w,v,q,len(err)); g.screenshot(path=f'{O}r{n}_{w}_{v}.png',full_page=True); g.close()
        a,c=[Image.open(f'{O}r{n}_1280_{v}.png').convert('RGB') for v in ('old','new')]
        print('PC差',n,a.size,c.size,ImageChops.difference(a,c).getbbox() if a.size==c.size else 'size')
    b.close()
