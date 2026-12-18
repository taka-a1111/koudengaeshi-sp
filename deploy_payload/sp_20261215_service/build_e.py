# 先方の 2026-12-18 14:16・14:24・14:28 の指示を反映した見本（build_e.py）
#   soryo2.html  … entries/42  送料無料のご利用ガイド（先方のデザイン案 60195256 の構成と文章。目次は挨拶状と同じ番号つき）
#   faq2.html    … entries/206 よくあるご質問（全部の質問を押すと開く形に。Q・Aの印を作り直し。文章は今のまま）
#   chumon2.html … entries/8   選べる4種のご注文方法（手順を番号つきの枠で区切った流れに。先方の画像 60195385）
#   全ページ共通：文章の右端をそろえる（kgs.css）。ほかのページは、見本の本文はそのままで kgs.css・kgs.js だけ新しくした版を別名で作る
# 使い方：作業フォルダ（本番の生HTML e8/e42/e206.html と、src＝このフォルダ）で python3 src/build_e.py
import re, sys
sys.path.insert(0, 'src')
from bs4 import BeautifulSoup
import build_b
from build_b import page
import build_c
from build_c import orig, toc, H
import build_d
BUILD = 'kgs-sample 2026-12-18 rev4'
UP = '<div class="kgs-up" align="right" style="margin-bottom: 10px;"><a href="#">ページトップへ</a></div>\n'

# ---------- 選べる4種のご注文方法：手順を番号つきの枠の流れに ----------
ZEN = '１２３４５６７８'
def fl(m):
    o = m[0].replace('<ol class="kgs-steps">', '<ol class="kgs-fl">')
    return re.sub(r'<i class="kgs-n">([１-８])<s>．</s></i>', lambda x: f'<i class="kgs-n">{ZEN.index(x[1]) + 1:02d}</i>', o)
C2 = re.sub(r'<ol class="kgs-steps">.*?</ol>', fl, build_c.C, flags=re.S)
assert C2.count('kgs-fl') == 3 and 'kgs-steps' not in C2

# ---------- 送料無料のご利用ガイド（先方のデザイン案の構成と文章） ----------
def bar(i, t): return f'<a id="{i}" name="{i}"></a>\n<h3 class="kgs-bar">{t}</h3>\n'
def plan(dk, head, key, big, sub, zone, href, btn):
    return f'<div class="kgs-plan{" kgs-dk" if dk else ""}"><b>{head}</b><span class="kgs-pk">{key}</span><strong>{big}</strong><span class="kgs-ps">{sub}</span><span class="kgs-pz">{zone}</span><a href="{href}">{btn}</a></div>\n'
S = '<div class="kgs-shead"><p>お届け先やご注文内容に合わせて、2種類のお届け方法をご用意しております。</p></div>\n'
S += toc([('plans', 'お届け方法の違い'), ('fees', '送料一覧'), ('faq', 'よくあるご質問')])
S += bar('plans', '2種類のお届け方法') + '<p>商品名の先頭に記載された「送料無料」「一括お届け」によって、送料の条件が異なります。</p>\n'
S += '<div class="kgs-plans">\n' + plan(1, '送料無料', '商品名に<span class="kgs-nb">【送料無料】</span>と記載', '1点から<br>送料無料', '個別配送にもおすすめ', '北海道・沖縄県への送料<i>935円</i>', f'{H}/SHOP/9997/list.html', '送料無料の商品を見る')
S += plan(0, '一括お届け', '商品名に<span class="kgs-nb">【一括お届け】</span>と記載', '11,000円<small>（税込）</small><br>以上で送料無料', 'お届け先1か所につき', '北海道・沖縄県への送料<i>935円〜</i>', f'{H}/SHOP/5898/list.html', '一括お届けの商品を見る') + '</div>\n'
S += bar('fees', '送料一覧')
S += ('<table class="kgs-tb kgs-fee"><thead><tr><th>商品・条件</th><th>北海道・沖縄県以外</th><th>北海道・沖縄県</th></tr></thead><tbody>'
      '<tr><th>送料無料の商品</th><td>無料</td><td>935円</td></tr>'
      '<tr><th>一括お届け<small>11,000円未満</small></th><td>715円</td><td>1,650円</td></tr>'
      '<tr><th>一括お届け<small>11,000円以上</small></th><td>無料</td><td>935円</td></tr></tbody></table>\n')
S += '<p class="kgs-small">※1回のご注文で、お届け先1か所ごとに判定します。</p>\n'
S += '<div class="kgs-box"><b>送料無料の商品と一括お届けの商品を一緒にご注文の場合</b><p>同じお届け先に両方の商品をお送りする場合、商品合計が11,000円（税込）未満ですと送料がかかります。</p></div>\n'
S += f'<div class="kgs-box"><b>北海道・沖縄県へのお届けについて</b><p>追加送料はカートや注文メールに自動反映されません。<a href="{H}/SHOP/K001.html">追加送料をカートに入れていただく</a>か、ご注文後にメールでご連絡いたします。</p></div>\n'
S += bar('faq', 'よくあるご質問') + '<div class="kgs-faq"><dl>\n'
for q, a in (('1点だけの注文でも送料無料ですか？', '商品名に【送料無料】と記載のある商品は、1点から送料無料です（北海道・沖縄県は935円）。'),
             ('お届け先が複数の場合はどうなりますか？', 'お届け先ごとに送料の条件が適用されます。一括お届けは各お届け先の商品合計が11,000円（税込）以上の場合に送料無料となります（北海道・沖縄県を除く）。'),
             ('自宅にまとめて届けてもらう場合は？', 'ご自宅など1か所にまとめてお届けする場合には、一括お届けの商品もご検討ください。')):
    S += f'<dt>{q}</dt>\n<dd>{a}</dd>\n'
S += '</dl></div>\n'
S += '<div class="kgs-tel2"><b>送料についてご不明な点はお気軽にご相談ください</b><a href="tel:0120994527">0120-994-527</a><span>受付時間　平日 9:00〜17:00</span></div>\n' + UP

# ほかのページ：見本の本文はそのまま、kgs.css・kgs.js だけ新しくした版（先方に送った見本は上書きしない）
REEMBED = {'aisatsu6': 'aisatsu7', 'noshi5': 'noshi6', 'oshiharai2': 'oshiharai3', 'nagare': 'nagare2', 'fukusu': 'fukusu2',
           'tokucho': 'tokucho2', 'tesage': 'tesage2', 'jiyubun': 'jiyubun2', 'mochu': 'mochu2', 'tokuten': 'tokuten2',
           'cashback': 'cashback2', 'point': 'point2', 'card': 'card2', 'houjin': 'houjin2'}

def reembed(src, out, css, js):
    t = open(src, encoding='utf-8').read()
    a = t.index('<!-- kg-service start -->'); b = t.index('<!-- kg-service end -->')
    t = t[:a] + '<!-- kg-service start -->\n<style>\n' + css + '</style>\n<script>\n' + js + '</script>\n' + t[b:]
    t = re.sub(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} (reembed {src}) -->', t, count=1)
    open(out, 'w', encoding='utf-8').write(t); print(out, len(t))

if __name__ == '__main__':
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    css, js = rd('kgs.css'), rd('kgs.js')
    build_b.BUILD = BUILD
    for x in ('div', 'ol', 'ul', 'li', 'a', 'h3', 'p', 'span', 'b', 'i', 'table', 'tr', 'td', 'th', 'small', 'strong', 'dl', 'dt', 'dd'):
        for nm, sp in (('chumon2', C2), ('soryo2', S)):
            assert len(re.findall(r'<%s\b' % x, sp)) == len(re.findall(r'</%s>' % x, sp)), (nm, x)
    for n, out, sp, cls in ((8, 'chumon2.html', C2, 'kgs-order'), (42, 'soryo2.html', S, 'kgs-ship')):
        body = f'<div class="free kgs {cls}">\n<div class="kgs-pconly">\n' + orig(f'e{n}.html') + '\n</div>\n<div class="kgs-sponly" style="display:none">\n' + sp + '</div>\n</div>\n'
        page(f'e{n}.html', out, '"kg-sub","kg-free"', body, css, js)
        open(f'src/body_entries{n}.html', 'w', encoding='utf-8').write(body)
    body = build_d.convert('e206.html')
    assert body.startswith('<div class="free kgs">')
    body = body.replace('<div class="free kgs">', '<div class="free kgs kgs-faq">', 1)
    page('e206.html', 'faq2.html', '"kg-sub","kg-free"', body, css, js)
    open('src/body_entries206.html', 'w', encoding='utf-8').write(body)
    if len(sys.argv) > 1:  # 例：python3 src/build_e.py ../koudengaeshi-sp/sp
        d = sys.argv[1]
        for s, o in REEMBED.items(): reembed(f'{d}/{s}.html', f'{o}.html', css, js)
