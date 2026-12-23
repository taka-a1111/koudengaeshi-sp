# フリーページの本文は25,000文字までなので、見た目を変えずに body_29_full.txt を縮めて body_29.txt を作る。使い方：python3 shrink2.py 2（shrink.py の結果 shrunk.json を使う）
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
spb = re.sub(r'<span class="kgs-om">.*?</span>', '', spb)
for a, c in ((' align="right" style="margin-bottom: 10px;"', ''), (' kgs-last kgs-solo', ''), (' kgs-sponly', ''), ('<div class="kgs-sponly">', '<div>'), ('<div class="kgs-nosi">', '<div>'), ('kgs-hl ', ''), ('kgs-hr ', ''), ('<div style="clear: both;"></div>\n', ''), ('<svg class="kgl-i" viewBox', '<svg viewBox')): spb = spb.replace(a, c)
spb = re.sub(r'(<a [^>]*target="_blank") title="[^"]*"', r'\1', spb); spb = re.sub(r'<a id="(nosi\d)" name="\1"></a>\n', r'<a id="\1"></a>\n', spb); spb = re.sub(r'\n\n+', '\n', spb)
pc = pc.replace('"' + H + '/', '"/')
spb = spb.replace('<div class="free kgs">', '<div class="free kgs" id="kgj">', 1)
JS = '''<script>
document.addEventListener('DOMContentLoaded',function(){
if(!matchMedia('(max-width:768px)').matches)return;
var d=document,q=function(s,f){[].forEach.call(d.querySelectorAll(s),f)};
q('.kgp-pc a[id],.kgp-pc a[name]',function(x){x.removeAttribute('id');x.removeAttribute('name')});
var h=location.hash&&d.getElementById(location.hash.slice(1));if(h)setTimeout(function(){h.scrollIntoView()},0);
q('#kg .k-faq dt',function(t,i){var a=t.nextElementSibling,b=d.createElement('button');b.type='button';b.className='k-tg';a.id='k-faq'+i;b.setAttribute('aria-controls',a.id);
function set(o){b.setAttribute('aria-label',o?'答えを閉じる':'答えを開く');b.setAttribute('aria-expanded',o);t.classList.toggle('k-open',o);a.classList.toggle('k-hide',!o)}
t.className='k-q';t.appendChild(b);set(false);t.onclick=function(){set(b.getAttribute('aria-expanded')!='true')}})});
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
def sel(x):
    x = x.replace('.kgs-wrap.kgs-sponly', '.kgs-wrap').replace(' svg.kgl-i', ' svg').replace(':is(.m_choden,.title_c,.kgs-bar,.kgx-st,.houjintitle)', '').replace('h3:is(.m_choden,.title_c)', 'h3').replace('h4:is(.m_choden2,.kgs-h4)', 'h4').replace(':is(h4.m_choden2,h4.tuiki2)', 'h4').replace('h3.m_choden', 'h3').replace('ol.kgl-st.kgl-ns', 'ol.kgl-ns')
    x = x.replace('html.kg-free #Journal .kgs.kgs.kgs', '#kgj#kgj').replace('html.kg-free #Journal .kgs-faq.kgn-fq', '#kgj .kgs-faq').replace('html.kg-free #Journal .kgs-', '#kgj .kgs-').replace('html.kg-free #Journal .kgs', '#kgj').replace('html.kg-free ', '').replace('#main-column:has(.kgs)', '#main-column').replace('#contents:has(.kgs)', '#contents')
    return x.replace('#wrapper.spsDrawerClose div#contents article div#main-column div#bread-crumb nav#bread-crumb-listTop ol li a', '#wrapper #contents #main-column #bread-crumb #bread-crumb-listTop li a')
def page(cssrules):
    R = []
    for x, d in cssrules:
        x = sel(x); d = [y.replace(H + '/', '/') for y in d]
        k = next((r for r in R if r[0] == x), None) if R and R[-1][0] == x else None   # 直前と同じセレクタはまとめる
        if k: k[1] += d
        else: R.append([x, list(d)])
    body = '\n'.join(f'{x}{{{";".join(d)}}}' for x, d in R)
    for v in re.findall(r'(--kgs-\w+):', body):
        if f'var({v})' not in body: body = re.sub(re.escape(v) + r':[^;}]*;?', '', body)
    c = '@media (max-width:768px){\n' + body + '\n.kgp-pc{display:none}\n}\n@media (min-width:769px){\n#Journal #kgj{display:none}\n#Journal .state_r ul{position:relative;left:-10px}\n}\n'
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
if __name__ == '__main__' and sys.argv[1:] == ['2']:   # 手でまとめた noshi_sp.css を使う
    spb = re.sub(r'</?tbody>', '', spb)
    for a, c in ((' class="kgs-l1"', ''), (' class="m_choden"', ''), (' class="m_choden2"', ''), ('kgs-fig kgs-paper', 'kgs-fig'), ('kgs-wrap kgl-eq', 'kgs-wrap'), ('kgl-st kgl-ns', 'kgl-st'), ('kgs-faq kgn-fq', 'kgs-faq'), (' class="kgs-in"', '')): spb = spb.replace(a, c)
    spb = re.sub(r'<span class="kgs-no" data-n="(\d)">[^<]*</span><span class="kgs-lb">', r'<i>\1</i><span>', spb).replace(' aria-hidden="true"', '').replace('id="kgj"', 'id="kg"')
    for q in ('kgs-', 'kgl-', 'kgn-'): spb = spb.replace(q, 'k-')
    x = f"<!-- kg-service 29 2026-12-23 start -->\n<style>\n{open('noshi_sp.css', encoding='utf-8').read()}</style>\n{JS}<!-- kg-service 29 2026-12-23 end -->\n{pc}{spb}"
    x = ''.join(c if ord(c) < 128 or c.encode('euc_jp', 'ignore') else '&#%d;' % ord(c) for c in x)
    assert 'vercel' not in x and '¥' not in x
    for tg in ('div', 'span', 'a', 'h3', 'h4', 'ul', 'ol', 'li', 'svg', 'dl', 'dt', 'dd', 'b', 'small', 'table', 'tr', 'th', 'td', 'p'):
        o, c = len(re.findall(r'<%s\b' % tg, x)), len(re.findall(r'</%s>' % tg, x)); assert o == c, (tg, o, c)
    open('body_29.txt', 'w', encoding='utf-8').write(x); print('文字数', len(x), '改行も2字と数えると', len(x) + x.count('\n'), hashlib.sha256(x.encode()).hexdigest())
