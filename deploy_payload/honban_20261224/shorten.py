# 本番に入れる body_N.txt を作る（本文は25,000字まで）。body_N_full.txt から、使わないJS・CSSを外し、CSSの書き出しを #kg に短くする。クラス名は見本のまま
#   2：PC用に今の本文を .kgp-pc に残し、スマホ用の見本の本文を足す
#   206：本文が長く2つ入れると上限を超えるので、今の本文を1つだけ残して一番外の div に id="kg" を付け、スマホのときだけ JS で目次・質問・「ページトップへ」の形を整える
# 使い方：python3 shorten.py 2 206 → compare.py で body_N_full.txt と1画素ずつ比べる
import re, sys, hashlib
def css_of(x, drop):
    c = re.search(r'<style>(.*?)</style>', x, re.S)[1]; c, n = re.subn(r'\n[^\n{]*(?:%s)[^\n{]*\{[^\n]*\}' % drop, '', c); print('外した規則', n, end=' ')
    c = c.replace('html.kg-free #Journal .kgs.kgs.kgs h3:is(.m_choden,.title_c,.kgs-bar,.kgx-st,.houjintitle)', '#kg#kg#kg h3').replace('html.kg-free #Journal .kgs h3:is(.m_choden,.title_c)', '#kg#kg h3')
    for a, b in (('.kgs-faq ', ' '), ('.kgs-order ', ' '), ('.kgs-txt', ' .kgs-txt'), ('.kgs ', ' '), ('.kgs{', '{'), ('.kgs>', '>')): c = c.replace('html.kg-free #Journal ' + a, '#kg#kg' + b)
    P = re.findall(r'@media \((max|min)-width:\d+px\)\{\n(.*?)\n\}(?=\n|$)', c, re.S); assert sum(len(b) for _, b in P) > len(c) - 600
    return '\n@media (max-width:768px){\n' + '\n'.join(b for k, b in P if k == 'max') + '\n}\n@media (min-width:769px){\n' + '\n'.join(b for k, b in P if k == 'min') + '\n}\n'
def out(n, css, js, body, tail=''):
    x = f'<!-- kg-service {n} 2026-12-24 start -->\n<style>{css}</style>\n{js}{body}\n{tail}<!-- kg-service {n} 2026-12-24 end -->\n'
    x = ''.join(c if ord(c) < 128 or c.encode('euc_jp', 'ignore') else '&#%d;' % ord(c) for c in x)
    assert 'vercel' not in x and '¥' not in x and '\\' not in x and css.count('{') == css.count('}')
    open(f'body_{n}.txt', 'w', encoding='utf-8').write(x); print(n, '文字数', len(x), '改行を2字と数えると', len(x) + x.count('\n'), dict(css=len(css), js=len(js + tail), body=len(body)), hashlib.sha256(x.encode()).hexdigest())
COM = r'\.kgs-nav|\.kgs-acc|li\.kgs-hide|\.kgs-pconly|#menu_left \.kgs-tg'
def p2():
    x = open('body_2_full.txt', encoding='utf-8').read(); i = x.index('<div class="kgp-pc">'); j = x.index('<div class="free kgs'); pc, sp = x[i:j].rstrip(), x[j:].strip()
    c = css_of(x, COM + r'|\.kgs-faq|h3\.m_choden\{scroll'); c = c.replace('\n.kgs em{font-style:normal}\n.kgs .kgs-note{margin:0 0 30px;line-height:1.7}\n.kgs .kgs-sponly{display:none}', '').replace('\n.kgs .kgs-sponly{display:none!important}', '')
    sp, k = re.subn(r'^<div class="free kgs([^"]*)">', r'<div class="free kgs\1" id="kg">', sp); assert k == 1
    for a in ('nouki', 'houhou', 'nagare', 'bangou'): o = f'<a name="{a}"></a>'; assert sp.count(o) == 1, a; sp = sp.replace(o, f'<a id="{a}" name="{a}"></a>')
    js = '''<script>
/* スマホでは、PC用の本文の目印を外し、#nouki などのリンクがスマホ用の本文へ飛ぶようにする */
document.addEventListener('DOMContentLoaded',function(){
if(!matchMedia('(max-width:768px)').matches)return;
document.querySelectorAll('#Journal .kgp-pc a').forEach(function(x){x.removeAttribute('id');x.removeAttribute('name')});
var h=location.hash&&document.getElementById(location.hash.slice(1));if(h)setTimeout(function(){h.scrollIntoView()},0)});
</script>
'''
    out(2, c, js, pc + '\n' + sp)
def p206():
    x = open('body_206_full.txt', encoding='utf-8').read(); c = css_of(x, COM + r'|\.free\.kgs|\.kgp-pc')
    c = c[:c.index('\n}\n')] + '\n#kg#kg>p:first-child{margin-top:24px}\n}\n@media (min-width:769px){\n#kg .kgs-tg{display:none}\n}\n'; assert c.count('@media') == 2   # 769px以上の指定は、横に回して幅が広がったときに開閉の印を隠すものだけ
    js = '''<script>
/* スマホのときだけ、目次・質問と答え・「ページトップへ」の形を整える（PCは今までのまま。JSが動かないときは答えが全部開いたまま） */
(function(){try{var K=document.getElementById('kg'),D=document;if(!K||!matchMedia('(max-width:768px)').matches)return;
var each=function(s,f){[].forEach.call(K.querySelectorAll(s),f)},mk=function(t,c,x){var e=D.createElement(t);e.className=c;e.textContent=x||'';return e};
each('#menu_left li',function(l,i){var a=l.firstElementChild,n=mk('span','kgs-no'),b=mk('span','kgs-lb',a.textContent);n.setAttribute('data-n',i+1);l.className='kgs-l1';a.textContent='';a.appendChild(n);a.appendChild(b)});
each('div[align=right]',function(e){e.className='kgs-up'});
each('dl>dt,dl>dd',function(e){var m=e.firstElementChild,x=m&&m.tagName==='IMG'?m.nextSibling:e.firstChild;if(x&&x.nodeType===3)x.nodeValue=x.nodeValue.trimStart()});
each('dl>dt',function(t,i){var d=t.nextElementSibling;if(!d||d.tagName!=='DD')return;var b=mk('button','kgs-tg'),o=false;b.type='button';d.id='kgs-faq'+i;b.setAttribute('aria-controls',d.id);
var set=function(){b.setAttribute('aria-label',o?'答えを閉じる':'答えを開く');b.setAttribute('aria-expanded',o);t.classList.toggle('kgs-open',o);d.classList.toggle('kgs-hide',!o)};
t.classList.add('kgs-q');t.appendChild(b);set();t.addEventListener('click',function(e){if(e.target.closest('a'))return;o=!o;set()})});
var h=D.querySelector('#Journal article>h2 a'),w=h?h.textContent.trim().split('　'):[];if(w.length===2){h.textContent='';w.forEach(function(s,i){h.appendChild(mk('span','kgs-t'+(i+1),s))})}
}catch(e){}})();
</script>
'''
    b = open('before_206.txt', encoding='utf-8').read().strip(); assert b.startswith('<div class="free">')   # 今の本文は div が1つ閉じられていないので、外側に枠を足さず、一番外の div に目印を付ける
    out(206, c, '', '<div class="free kgs kgs-faq" id="kg">' + b[18:], js)
if __name__ == '__main__':
    for n in map(int, sys.argv[1:]): {2: p2, 206: p206}[n]()
