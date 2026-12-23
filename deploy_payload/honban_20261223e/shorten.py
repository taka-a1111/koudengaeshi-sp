# 本番に入れる body_8.txt を作る（本文は25,000字まで）。body_8_full.txt から、このページで使わないJS・CSSを外し、CSSの書き出しを #kg に短くする。クラス名は見本のまま
# 使い方：python3 shorten.py → compare.py で body_8_full.txt と1画素ずつ比べる
import re, hashlib
x = open('body_8_full.txt', encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', x, re.S)[1]; i = x.index('<div class="kgp-pc">'); j = x.index('<div class="free kgs'); pc, sp = x[i:j].rstrip(), x[j:].strip()
# このページにない部品（開閉・スライド・よくあるご質問）の指定
css, n = re.subn(r'\n[^\n{]*(?:\.kgs-tg|\.kgs-nav|\.kgs-accb|\.kgs-faq|li\.kgs-hide)[^\n{]*\{[^\n]*\}', '', css); print('外した規則', n)
css = css.replace('@media (min-width:769px){\n.kgs .kgs-note{margin:0 0 30px;line-height:1.7}\n.kgs .kgs-sponly{display:none}\n}\n', '')
css = css.replace('html.kg-free #Journal .kgs.kgs.kgs h3:is(.m_choden,.title_c,.kgs-bar,.kgx-st,.houjintitle)', '#kg#kg#kg h3.m_choden').replace('html.kg-free #Journal .kgs h3:is(.m_choden,.title_c)', '#kg#kg h3.m_choden')
css = css.replace('html.kg-free #Journal .kgs-order ', '#kg#kg ').replace('html.kg-free #Journal .kgs ', '#kg#kg ').replace('html.kg-free #Journal .kgs{', '#kg#kg{')
P = re.findall(r'@media \((max|min)-width:\d+px\)\{\n(.*?)\n\}(?=\n|$)', css, re.S); assert sum(len(b) for _, b in P) > len(css) - 400   # スマホの指定を1つにまとめる
css = '\n@media (max-width:768px){\n' + '\n'.join(b for k, b in P if k == 'max') + '\n}\n@media (min-width:769px){\n' + '\n'.join(b for k, b in P if k == 'min') + '\n}\n'
assert 'kgs-pconly' not in sp; css = re.sub(r'\n#kg#kg \.kgs-pconly\{[^\n]*\}', '', css)
JS = '''<script>
/* スマホでは、PC用の本文の目印を外し、#cart などのリンクがスマホ用の本文へ飛ぶようにする */
document.addEventListener('DOMContentLoaded',function(){
if(!matchMedia('(max-width:768px)').matches)return;
document.querySelectorAll('#Journal .kgp-pc a').forEach(function(x){x.removeAttribute('id');x.removeAttribute('name')});
var h=location.hash&&document.getElementById(location.hash.slice(1));if(h)setTimeout(function(){h.scrollIntoView()},0)});
</script>'''
sp = sp.replace('<div class="free kgs kgs-order">', '<div class="free kgs kgs-order" id="kg">', 1)
for k, a in enumerate(('cart', 'excel', 'fax', 'tel'), 1):   # 以前からの目印 #eraberu1〜4 でも開けるようにする（見た目は変わらない）
    o = f'<a id="{a}" name="{a}"></a>'; assert sp.count(o) == 1; sp = sp.replace(o, o + f'<a id="eraberu{k}"></a>')
x = f'<!-- kg-service 8 2026-12-23 start -->\n<style>{css}</style>\n{JS}\n{pc}\n{sp}\n<!-- kg-service 8 2026-12-23 end -->\n'
x = ''.join(c if ord(c) < 128 or c.encode('euc_jp', 'ignore') else '&#%d;' % ord(c) for c in x)
assert 'vercel' not in x and '¥' not in x and '\\' not in x.replace('\\u3000', ''); assert css.count('{') == css.count('}')
open('body_8.txt', 'w', encoding='utf-8').write(x); print('文字数', len(x), '改行を2字と数えると', len(x) + x.count('\n'), dict(css=len(css), js=len(JS), pc=len(pc), sp=len(sp)), hashlib.sha256(x.encode()).hexdigest())
