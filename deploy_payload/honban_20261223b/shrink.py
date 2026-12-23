# フリーページの本文は25,000文字までなので、見た目を変えずに body_29_full.txt を縮めて body_29.txt を作る。使い方：python3 shrink.py
#   1 このページのスマホ表示で使わないCSSと、外しても計算結果が変わらない指定を、8つの幅・備考の開閉の両方で確かめながら取り除く
#   2 PC用の本文から、画面に出ないコメントだけを除く（表示される部分は今のまま）  3 URLを / から始まる形に、JSは使う分だけにする
import re, os, sys, json, subprocess, time, base64, hashlib
sys.path.append('../honban_20261222')
from playwright.sync_api import sync_playwright
from rehearse import live, UA, B, INV, px
import importlib.util
sp = importlib.util.spec_from_file_location('b22', '../honban_20261222/build.py'); b22 = importlib.util.module_from_spec(sp); sp.loader.exec_module(b22)
H = 'https://koudengaesi-e-shop.net'
full = open('body_29_full.txt', encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', full, re.S)[1]
pc = full[full.index('<div class="kgp-pc">'):full.index('<div class="free kgs">')]; spb = full[full.index('<div class="free kgs">'):]
pc = re.sub(r'\n\s*\n+', '\n', re.sub(r'<!--.*?-->', '', pc, flags=re.S)).strip() + '\n'
spb = spb.replace(H + '/', '/').replace(' style="display:none"', '').replace('style="display:none;margin-bottom:8px"', 'style="margin-bottom:8px"').replace('kgs-l1 kgs-solo', 'kgs-l1').strip() + '\n'
spb = spb.replace('<div class="free kgs">', '<div class="free kgs" id="kgj">', 1)
JS = '''<script>
document.addEventListener('DOMContentLoaded',function(){
if(!matchMedia('(max-width:768px)').matches)return;
var d=document,q=function(s,f){[].forEach.call(d.querySelectorAll(s),f)};
q('.kgp-pc a[id],.kgp-pc a[name]',function(x){x.removeAttribute('id');x.removeAttribute('name')});
var h=location.hash&&d.getElementById(decodeURIComponent(location.hash.slice(1)));if(h)setTimeout(function(){h.scrollIntoView()},0);
q('#kgj .kgs-faq dt',function(t,i){var a=t.nextElementSibling,b=d.createElement('button');b.type='button';b.className='kgs-tg';a.id='kgs-faq'+i;b.setAttribute('aria-controls',a.id);
function set(o){b.setAttribute('aria-label',o?'答えを閉じる':'答えを開く');b.setAttribute('aria-expanded',o);t.classList.toggle('kgs-open',o);a.classList.toggle('kgs-hide',!o)}
t.classList.add('kgs-q');t.appendChild(b);set(false);t.addEventListener('click',function(){set(b.getAttribute('aria-expanded')!=='true')})})});
</script>
'''
PRE = 'html.kg-free #Journal .kgs'
def decls(d):
    o = ['']; k = 0; s = None
    for c in d:
        if s: s = None if c == s else s
        elif c in '"\'': s = c
        elif c == '(': k += 1
        elif c == ')': k -= 1
        if c == ';' and not s and not k: o.append('')
        else: o[-1] += c
    return [x.strip() for x in o if x.strip()]
rules = []
for h, d in b22.blocks(css):
    if h.startswith('@media') and 'max-width:768' in h: rules += [[s, decls(c)] for s, c in b22.blocks(d)]
    elif h.startswith('@'): print('除いた', h)
    else: rules.append([h, decls(d)])
rules = [r for r in rules if '.kgp-pc' not in r[0]]
def page(cssrules, w=None):
    c = '@media (max-width:768px){\n' + '\n'.join(f'{s}{{{";".join(d)}}}' for s, d in cssrules) + '\n#Journal .kgp-pc{display:none}\n}\n'
    c += '@media (min-width:769px){\n#Journal .free#kgj{display:none}\n/* 今の本文の閉じ忘れの div を閉じた分のずれを戻す */\n#Journal .state_r ul{position:relative;left:-10px}\n}\n'
    return f'<!-- kg-service 29 2026-12-23 start -->\n<style>\n{c}</style>\n{JS}<!-- kg-service 29 2026-12-23 end -->\n{pc}{spb}'
OPT = r'''(R)=>{   // R=[[selector,[decl]]]。window.__kg に sheet と状態を置く
 const st=document.createElement('style');document.head.appendChild(st);const sh=st.sheet;[...document.querySelectorAll('style')].filter(s=>s.textContent.includes('.kgp-pc{display:none}')).forEach(s=>s.remove());
 const mk=(s,d)=>s+'{'+d.join(';')+'}';R.forEach((r,i)=>{sh.insertRule(mk(r[0],r[1]),i)});st.sheet.insertRule('#Journal .kgp-pc{display:none}',R.length);
 const t=document.createElement('div');const L=d=>{t.style.cssText=d.replace(/!important/g,'');return [...t.style]};
 window.__kg={sh,R,mk,L,els(s){const m=s.match(/::(before|after)/);const b=s.replace(/::[a-z-]+(\([^)]*\))?/g,'').replace(/:(hover|active|focus-visible|focus|visited)\b/g,'');try{return [[...document.querySelectorAll(b)],m?m[0]:null]}catch(e){return [[],null,1]}},
  read(E,p,P){let o='';for(const e of E){const s=getComputedStyle(e,p);for(const k of P)o+=s.getPropertyValue(k)+'|'}return o}};return true}'''
TRY = r'''([i,j])=>{const K=window.__kg,[s,d]=K.R[i];const P=K.L(d[j]);if(!P.length)return false;const parts=K.split(s);let S=parts.map(x=>K.els(x));const a=S.map(([E,p])=>K.read(E,p,P)).join('#');
 const nd=d.filter((_,k)=>k!==j);K.sh.deleteRule(i);K.sh.insertRule(K.mk(s,nd),i);const b=S.map(([E,p])=>K.read(E,p,P)).join('#');K.sh.deleteRule(i);K.sh.insertRule(K.mk(s,d),i);return a===b}'''
DROP = r'''([i,j])=>{const K=window.__kg,r=K.R[i];r[1].splice(j,1);K.sh.deleteRule(i);K.sh.insertRule(K.mk(r[0],r[1]),i)}'''
SPLIT = r'''window.__kg.split=s=>{const o=[''];let d=0;for(const c of s){if('(['.includes(c))d++;if(')]'.includes(c))d--;if(c===','&&!d)o.push('');else o[o.length-1]+=c}return o.map(x=>x.trim())};true'''
if __name__ == '__main__':
    old = live(29)
    if 'kg-service 29' in old: old = open('/tmp/p29.html', encoding='utf-8').read()
    def splice(t, x):
        i = t.index('<div class="journal-cont">') + 26; j = t.index('<div class="state_r">', i); j = t.rindex('</div>', i, j); return t[:i] + '\n      <p> ' + x.strip() + ' </p>\n    ' + t[j:]
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
        def op(html, w, opened):
            c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=True, has_touch=True, ignore_https_errors=True, user_agent=UA); g = c.new_page()
            c.route('**/*', lambda r: r.abort() if any(k in r.request.url for k in ('google', 'yimg', 'yahoo', 'ec-optimizer')) else r.continue_()); c.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
            u = B % 29 + f'?shr={w}{opened}'; c.route(u, lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=html)); g.goto(u, wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(3000)
            g.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
            if opened: g.evaluate("document.querySelectorAll('#kgj .kgs-faq dt').forEach(e=>e.click())")
            return g
        html = splice(old, page(rules)); G = [op(html, w, o) for w, o in ((390, 0), (336, 0), (320, 0), (360, 1), (412, 0), (504, 0), (600, 0), (768, 1))]
        for g in G: g.evaluate(OPT, rules); g.evaluate(SPLIT)
        for g in G: g.wait_for_timeout(300)
        n0 = sum(len(d) for _, d in rules); keep = []
        # 使わないセレクタを落とす（:active などの状態と、計測の画像の指定は残す）
        T = r'''s=>{const [E,p,x]=window.__kg.els(s);return x?-1:E.length}'''
        for i in range(len(rules)):
            L = G[0].evaluate('s=>window.__kg.split(s)', rules[i][0]); ok = [x for x in L if 'TRACKING' in x or 'spsDrawer' in x or any(g.evaluate(T, x) for g in (G[0], G[3]))]; keep.append(ok)
        print('規則', len(rules), '→', sum(1 for k in keep if k))
        for i in range(len(rules) - 1, -1, -1):
            s, d = rules[i]
            if not keep[i]: continue
            if re.search(r':(active|hover|focus)', s) or 'spsDrawer' in s: continue
            for j in range(len(d) - 1, -1, -1):
                if d[j].startswith('--'): continue
                if all(g.evaluate(TRY, [i, j]) for g in G):
                    for g in G: g.evaluate(DROP, [i, j])
                    d.pop(j)
        out = [[','.join(k), d] for k, (s, d) in zip(keep, rules) if k and d]
        print('指定', n0, '→', sum(len(d) for _, d in out)); b.close()
    json.dump(out, open('/tmp/shrunk.json', 'w'), ensure_ascii=False)
    x = page(out); print('文字数', len(x)); open('body_29.txt', 'w', encoding='utf-8').write(x)
