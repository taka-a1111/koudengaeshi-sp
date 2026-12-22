# 本番に入れる2ページ（entries/60 会社・法人向け＝見本 houjin4、entries/232 完全自由文挨拶状＝見本 jiyubun7）の材料を作る
# head追記（全ページ共通）には入れず、各フリーページの中だけに入れる。見本のCSSから、そのページで使う規則だけを残す。使い方：python3 build.py
import re, os, subprocess, time
from playwright.sync_api import sync_playwright
SP = os.path.abspath('../../sp'); IMG = 'https://koudengaesi-e-shop.net/pic-labo/kg_jiyubun_omoi.jpg'
PAGES = [(60, 'houjin4'), (232, 'jiyubun7')]
DYN = re.compile(r'spsDrawerOpen')
def blocks(c):
    c = re.sub(r'/\*.*?\*/', '', c, flags=re.S); i = 0; out = []
    while True:
        j = c.find('{', i)
        if j < 0: break
        d = 1; k = j + 1
        while d: d += {'{': 1, '}': -1}.get(c[k], 0); k += 1
        out.append((c[i:j].strip(), c[j+1:k-1])); i = k
    return out
def split(s):
    o = ['']; d = 0
    for ch in s:
        d += {'(': 1, ')': -1, '[': 1, ']': -1}.get(ch, 0)
        if ch == ',' and d == 0: o.append('')
        else: o[-1] += ch
    return [x.strip() for x in o]
TEST = '''(a)=>a.map(s=>{const t=s.replace(/::[a-z-]+(\\([^)]*\\))?/g,'').replace(/:(before|after|hover|active|focus-visible|focus|visited)\\b/g,'').trim();try{return !!document.querySelector(t||'*')}catch(e){return 'ERR '+t}})'''
JS = '''<script>
(function(){try{if(!window.matchMedia('(max-width:768px)').matches)return;
 document.addEventListener('DOMContentLoaded',function(){
  [].forEach.call(document.querySelectorAll('#Journal .kgs>.kgs-pconly a[id],#Journal .kgs>.kgs-pconly a[name]'),function(x){x.removeAttribute('id');x.removeAttribute('name');});
  var hs=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(hs)setTimeout(function(){hs.scrollIntoView();},0);
  var a=document.querySelector('#Journal article>h2 a');if(!a||a.querySelector('.kgs-t1'))return;
  var t=a.textContent.trim().split('　');if(t.length!==2)return;a.textContent='';
  ['kgs-t1','kgs-t2'].forEach(function(c,i){var s=document.createElement('span');s.className=c;s.textContent=t[i];a.appendChild(s);});
 });}catch(e){}})();
</script>
'''
if __name__ == '__main__':
    s = subprocess.Popen(['python3', '-m', 'http.server', '8772', '-d', SP], stdout=-3, stderr=-3); time.sleep(1)
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY'], 'bypass': '127.0.0.1'}, args=['--ignore-certificate-errors'])
        for n, f in PAGES:
            t = open(f'{SP}/{f}.html', encoding='utf-8').read()
            i = t.index('<!-- kg-service start -->'); css = t[t.index('<style>', i) + 7:t.index('</style>', i)]
            i = t.index('<div class="free'); body = t[i:t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i)]
            body = body[:body.index('<div class="state_r">')].rstrip()
            assert body.endswith('</div>'); body = body[:-6].rstrip() + '\n'      # 最後の1つは .journal-cont の閉じ
            # 本文を保存すると、配信のときに <p> 本文 </p> で包まれる。見本に写っていたその枠は材料から外す
            body, k = re.subn(r'<p>\s*(?=<!--)', '', body, count=1); assert k == 1
            i = body.index('<div class="kgs-sponly') if 'kgs-sponly' in body else len(body); q = body.rindex('</div> </p>', 0, i); body = body[:q + 6] + body[q + 11:]
            body = body.replace('https://koudengaeshi-sp.vercel.app/sp/img/jiyubun-omoi.jpg', IMG)
            pages = []
            for w in (390, 1280):
                g = b.new_context(viewport={'width': w, 'height': 844}, is_mobile=w < 769, ignore_https_errors=True).new_page()
                g.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url or (r.request.resource_type in ('script', 'stylesheet') and 'google' not in r.request.url) else r.abort())
                g.goto(f'http://127.0.0.1:8772/{f}.html', wait_until='domcontentloaded', timeout=60000); g.wait_for_timeout(2000); pages.append(g)
            def keep(sel, decl):
                L = split(sel); R = [g.evaluate(TEST, L) for g in pages]
                e = [r for x in R for r in x if isinstance(r, str)]; assert not e, e[:3]
                return ','.join(x for x, *h in zip(L, *R) if any(h) or DYN.search(x))
            out = []; tot = 0
            for h, d in blocks(css):
                if h.startswith('@media') or h.startswith('@supports'):
                    q = [(keep(a, c), c) for a, c in blocks(d)]; tot += len(q); q = [f'{a}{{{c.strip()}}}' for a, c in q if a]
                    if q: out.append(h + '{\n' + '\n'.join(q) + '\n}')
                elif h.startswith('@'): out.append(f'{h}{{{d}}}'); print('そのまま', h)
                else:
                    a = keep(h, d); tot += 1
                    if a: out.append(f'{a}{{{d.strip()}}}')
            out.append('/* PCは今と1pxも変えない：外側の枠の中の空の段落に付く余白を消す */\n@media (min-width:769px){\nhtml.kg-free #Journal .free.kgs>p,html.kg-free #Journal .free.kgs>.kgs-pconly>p{margin:0!important;padding:0!important;width:auto}\n}')
            css2 = '\n'.join(out); assert 'vercel' not in css2 + body, re.findall(r'.{60}vercel.{40}', css2 + body)
            head = f'<!-- kg-service {n} 2026-12-22 start -->\n<style>\n{css2}\n</style>\n' + (JS if n == 232 else '') + f'<!-- kg-service {n} 2026-12-22 end -->\n'
            # 管理画面の文字コードで化けないよう、JISにない記号は数字の書き方にする
            body = ''.join(c if ord(c) < 128 or c.encode('euc_jp', 'ignore') else '&#%d;' % ord(c) for c in body)
            for tg in ('div', 'span', 'a', 'h3', 'ul', 'li', 'svg', 'figure', 'b', 'small'):
                o, c = len(re.findall(r'<%s\b' % tg, body)), len(re.findall(r'</%s>' % tg, body)); assert o == c, (n, tg, o, c)
            # headタグ欄に何か入れると、お店共通のheadタグ（Google広告の計測タグ）がそのページだけ出なくなる（12/22 に本番で確認）。だから本文の先頭に入れ、headタグ欄は空のままにする
            body = head + body; open(f'body_{n}.txt', 'w', encoding='utf-8').write(body)
            print(n, f, '規則', tot, '→', css2.count('{'), 'head', len(head), '字 body', len(body), '字', '円記号', '¥' in head + body)
        b.close()
    s.kill()
