# 先方の 2026-12-20〜21 の修正指示を反映した見本（build_h.py）
#   jiyubun5.html … entries/232 完全自由文：目次と「10万円以上無料」の枠を入れ替え、4つの項目を画像 60214793 の形に、項目の下の文を削除・上の文を指定の2文で中央揃え
#   soryo4.html   … entries/42  送料：お届け方法のカードを先方のファイル 60218437 の形に（文章もファイルのとおり）、見出しをダークグレーの帯に、ページ下の電話の案内を削除
#   tesage5.html  … entries/36  手提げ袋：お届け方法による違いを画像 60220954 の形に、「商品に合ったサイズ」「白無地の手提げ袋」を外して写真 60220955 を入れる
# 送料の「よくあるご質問」「送料一覧」の「1点から送料無料」は、先方に条件を確認中のため今のまま。
# 使い方：作業フォルダ（本番の生HTML e232/e42/e36.html と、src＝このフォルダ）で python3 src/build_h.py
import re, sys
sys.path.insert(0, 'src')
import build_b
from build_b import page
from build_c import orig, toc
import build_e, build_g
from build_g import I, wrap, H, TRUCK
BUILD = 'kgs-sample 2026-12-21 design-h'

# ---------- 完全自由文（entries/232） ----------
J = build_g.J
TOCJ = toc([('jiyuu1', '香典返しの完全自由文挨拶状について'), ('jiyuu2', 'ご利用方法'), ('jiyuu3', 'ご利用にあたっての注意点')])
m = re.match(r'(<div class="kgx-offer">.*?</div>\n)', J, re.S)
assert m and J[len(m[1]):].startswith(TOCJ)
J = TOCJ + m[1] + J[len(m[1]) + len(TOCJ):]
g = re.search(r'<div class="kgx-g2">((?:<div class="kgx-fe"><svg.*?</svg>[^<]+</div>){4})</div>\n', J, re.S)
assert g
cards = ''.join(f'<div class="kgx-fe2"><span class="kgx-ic">{s}</span><b>{t}</b></div>' for s, t in re.findall(r'<div class="kgx-fe">(<svg.*?</svg>)([^<]+)</div>', g[1], re.S))
assert cards.count('kgx-fe2') == 4
P1 = '<p>お世話になった方々へ、感謝の気持ちや故人への想いをご自身の言葉でお伝えいただけます。</p>\n'
P2 = '<p>お客様にご用意いただいた文章を、香典返し専用の二つ折りカードに丁寧にレイアウトし、印刷して商品にお添えいたします。</p>\n'
old = P1 + g[0] + P2
assert J.count(old) == 1
J = J.replace(old, P1.replace('<p>', '<p class="kgx-ctr">') + P2.replace('<p>', '<p class="kgx-ctr">') + '<div class="kgx-g2 kgx-fc">' + cards + '</div>\n')

# ---------- 送料（entries/42） ----------
S = build_e.S
p = re.search(r'<div class="kgs-plans">\n.*?</div>\n</div>\n', S, re.S)
assert p and p[0].count('kgs-plan"') + p[0].count('kgs-plan ') == 2
def sc(head, key, price, sub, zone, href, btn):
    return f'<div class="kgs-sc"><b>{head}</b><div><p>{key}</p><p class="kgs-sp">{price}<span>（税抜）</span><strong>以上で送料無料</strong></p><p>{sub}</p><div class="kgs-sf">北海道・沖縄県への送料<strong>{zone}</strong></div><a href="{href}">{btn}</a></div></div>\n'
NEW = '<div class="kgs-sg">\n' + sc('送料無料', '商品名に【送料無料】と記載', '2,600円', '個別配送にもおすすめ', '935円', f'{H}/SHOP/9997/list.html', '送料無料の商品を見る') \
    + sc('一括お届け', '商品名に【一括お届け】と記載', '10,000円', 'お届け先1か所につき', '935円〜', f'{H}/SHOP/5898/list.html', '一括お届けの商品を見る') + '</div>\n'
S = S.replace(p[0], NEW)
tel = re.search(r'<div class="kgs-tel2">.*?</div>\n', S)
assert tel
S = S.replace(tel[0], '')

# ---------- 手提げ袋（entries/36） ----------
T = build_g.T
f2 = re.search(r'<div class="kgx-g2"><div class="kgx-fe kgx-w">.*?商品に合ったサイズ.*?白無地の手提げ袋.*?</div></div>\n', T, re.S)
assert f2 and f2[0].count('kgx-fe ') == 2
T = T.replace(f2[0], '<div class="kgx-img kgx-bag"><img src="img/tesage-bag.jpg" alt="白無地の手提げ袋"></div>\n')
d = re.search(r'<div class="kgx-g2"><div class="kgx-dl">.*?</p></div></div></div>\n', T, re.S)
assert d and d[0].count('kgx-dl') == 2
HOUSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#A1854E" d="M12 2.5 1.5 11h2.8v10.5h15.4V11h2.8l-3.3-2.7V4h-2.6v2.2zM9.5 21.5v-6.5h5v6.5zM11 9.2a1.4 1.4 0 1 1 2.8 0v1.8H11z"/><path fill="#A1854E" d="M2.5 22.3h19v.9h-19z"/></svg>'
VAN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#45474C" d="M5 6h11v10H5zM16.5 9H20l2.5 3.5V16h-6zM18 10.3v2.4h3.2l-1.7-2.4z"/><circle cx="8.5" cy="17.5" r="2.2" fill="#45474C" stroke="#F0EEE9" stroke-width="1.2"/><circle cx="18.5" cy="17.5" r="2.2" fill="#45474C" stroke="#F0EEE9" stroke-width="1.2"/><path fill="#F0EEE9" d="M8.2 8.3h4.6v4.6H8.2z"/><path fill="none" stroke="#45474C" stroke-width=".9" d="M8.9 9h3.2v3.2H8.9zM10.5 9v1.4"/><path stroke="#45474C" stroke-width="1.2" stroke-linecap="round" d="M1 8h2.5M.5 11h3M1 14h2.5"/></svg>'
def dw(head, ic, big, gold, txt):
    return f'<div class="kgx-dw"><b>{head}</b><div><span class="kgx-ic">{ic}</span><div><strong{" class=\"kgx-gold\"" if gold else ""}>{big}</strong><p>{txt}</p></div></div></div>\n'
T = T.replace(d[0], '<div class="kgx-dv">\n' + dw('ご自宅へのお届け', HOUSE, '無料', True, 'ご購入点数分までご用意いたします。')
              + dw('先様への直接配送', VAN, '原則<span class="kgs-nb">お付けしません</span>', False, '必要な場合はご注文時にご指定ください。') + '</div>\n')

if __name__ == '__main__':
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    css, js = rd('kgs.css'), rd('kgs.js')
    build_b.BUILD = BUILD
    for x in (J, S, T):
        for tg in ('div', 'a', 'p', 'h3', 'b', 'svg', 'ul', 'li', 'figure', 'strong', 'small', 'span', 'dl', 'dt', 'dd', 'table'):
            assert len(re.findall(r'<%s\b' % tg, x)) == len(re.findall(r'</%s>' % tg, x)), tg
    for n, o, sp in ((232, 'jiyubun5', J), (36, 'tesage5', T)):
        body = wrap(f'e{n}.html', sp)
        page(f'e{n}.html', o + '.html', '"kg-sub","kg-free"', body, css, js)
        open(f'src/body_entries{n}.html', 'w', encoding='utf-8').write(body)
    body = '<div class="free kgs kgs-ship">\n<div class="kgs-pconly">\n' + orig('e42.html') + '\n</div>\n<div class="kgs-sponly" style="display:none">\n' + S + '</div>\n</div>\n'
    page('e42.html', 'soryo4.html', '"kg-sub","kg-free"', body, css, js)
    open('src/body_entries42.html', 'w', encoding='utf-8').write(body)
