# 本番に入れる body_N.txt を作る（本文は25,000字まで）。body_N_full.txt から、使わないJS・CSSを外し、CSSの書き出しを #kg に短くする。クラス名は見本のまま
#   3ページとも、PC用に今の本文を .kgp-pc に残し、スマホ用の見本の本文を足す
# 使い方：python3 shorten.py 3 36 7 → compare.py で body_N_full.txt と1画素ずつ比べる
import re, sys, hashlib
DROP = r'\.kgs-nav|\.kgs-acc|li\.kgs-hide|\.kgs-pconly|#menu_left \.kgs-tg|\.kgs-faq'
def css_of(x):
    c = re.search(r'<style>(.*?)</style>', x, re.S)[1]; c, n = re.subn(r'\n[^\n{]*(?:%s)[^\n{]*\{[^\n]*\}' % DROP, '', c); print('外した規則', n, end=' ')
    c = c.replace('html.kg-free #Journal .kgs.kgs.kgs ', '#kg#kg#kg ')
    for a in ('.kgs', '.kgx', '.kgs-cb'): c = c.replace(f'html.kg-free #Journal {a} ', '#kg#kg ')
    c = c.replace('html.kg-free #Journal .kgs{', '#kg#kg{').replace('html.kg-free #Journal .kgx{', '#kg#kg .kgx{').replace('html.kg-free #Journal .kgx>', '#kg#kg .kgx>')
    left = set(re.findall(r'html\.kg-free #Journal \.kg\S*', c)); assert not left, left
    P = re.findall(r'@media \((max|min)-width:\d+px\)\{\n(.*?)\n\}(?=\n|$)', c, re.S); assert sum(len(b) for _, b in P) > len(c) - 700, (sum(len(b) for _, b in P), len(c))
    return '\n@media (max-width:768px){\n' + '\n'.join(b for k, b in P if k == 'max') + '\n}\n@media (min-width:769px){\n' + '\n'.join(b for k, b in P if k == 'min') + '\n}\n'
JS = '''<script>
/* スマホでは、PC用の本文の目印を外し、ページ内リンクがスマホ用の本文へ飛ぶようにする */
document.addEventListener('DOMContentLoaded',function(){
if(!matchMedia('(max-width:768px)').matches)return;
document.querySelectorAll('#Journal .kgp-pc a').forEach(function(x){x.removeAttribute('id');x.removeAttribute('name')});
var h=location.hash&&document.getElementById(location.hash.slice(1));if(h)setTimeout(function(){h.scrollIntoView()},0)});
</script>
'''
# 一覧ページ（categories/1242・1250）では、足したデザインとスマホ用の本文を外して、元の本文に戻す（../honban_20261224b を参照）
OFF = "<script>if(!document.getElementById('Journal'))document.querySelectorAll('article style,.kgp-pc~.kgs').forEach(function(e){e.remove()})</script>\n"
def make(n):
    x = open(f'body_{n}_full.txt', encoding='utf-8').read(); i = x.index('<div class="kgp-pc">'); j = x.index('<div class="free kgs'); pc, sp = x[i:j].rstrip(), x[j:].strip()
    assert open(f'before_{n}.txt', encoding='utf-8').read().strip() in pc
    css = css_of(x); sp, k = re.subn(r'^<div class="free kgs([^"]*)">', r'<div class="free kgs\1" id="kg">', sp); assert k == 1
    ids = re.findall(r'<a[^>]* id="([^"]+)"', sp); assert len(ids) == len(set(ids))
    if '"✓"' in css:   # チェックの印は、CSSの中では文字を置き換えられないので、li の data-c に入れて出す
        css = css.replace('content:"✓"', 'content:attr(data-c)'); a, z = sp.index('<ul class="kgx-chk'), sp.index('</ul>', sp.index('<ul class="kgx-chk')); sp = sp[:a] + sp[a:z].replace('<li>', '<li data-c="✓">') + sp[z:]; assert sp.count('class="kgx-chk') == 1
    js = JS if re.search(r'<a[^>]*(?:id|name)=', pc + sp) else ''
    x = f'<!-- kg-service {n} 2026-12-25 start -->\n<style>{css}</style>\n{js}{pc}\n{sp}\n{OFF}<!-- kg-service {n} 2026-12-25 end -->\n'
    x = ''.join(c if ord(c) < 128 or c.encode('euc_jp', 'ignore') else '&#%d;' % ord(c) for c in x)
    assert '&#' not in x[x.index('<style>'):x.index('</style>')], 'CSSの中に置き換えた文字がある'
    assert 'vercel' not in x and '¥' not in x and '\\' not in css + js + sp and css.count('{') == css.count('}')
    open(f'body_{n}.txt', 'w', encoding='utf-8').write(x); print(n, '文字数', len(x), '改行を2字と数えると', len(x) + x.count('\n'), dict(css=len(css), js=len(js), pc=len(pc), sp=len(sp)), 'div', sp.count('<div'), sp.count('</div'), hashlib.sha256(x.encode()).hexdigest()[:16], ids)
if __name__ == '__main__':
    for n in map(int, sys.argv[1:]): make(n)
