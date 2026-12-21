# 先方の 2026-12-21 12:37・12:39・14:25 の指示を反映した見本（build_i.py）
#   oshiharai5.html … entries/3  お支払い方法：先方の文章に差し替え、ロゴ5点（60225265〜60225269）を入れる。コンビニ・銀行ATM・ネットバンキングの支払い手順と、領収書の印刷手順を削除
#   soryo5.html     … entries/42 送料：送料無料のカードを「商品名に【送料無料】がついた商品は 1点から送料無料」に
# お支払い方法は、PCは今の本文のまま（kgs-pconly）、スマホだけ新しい文章（kgs-sponly）。
# コンビニ払いの注意2点（30万円以上・セブンイレブン不可）は先方の了承（14:25）で残す。
# 先方の文章からの直し：「AMEX、 JCB、の各カード」→「AMEX、JCBの各カード」、Amazon Pay の文末に「。」を補った
# 使い方：作業フォルダ（本番の生HTML e3/e42.html と、src＝このフォルダ）で python3 src/build_i.py
import re, sys
sys.path.insert(0, 'src')
import build_b
from build_b import page
from build_c import orig
from build_g import H
import build_h
BUILD = 'kgs-sample 2026-12-21 design-i'
UP = '<div class="kgs-up" align="right" style="margin-bottom: 10px;"><a href="#">ページトップへ</a></div>\n'
def h3(i, t): return f'<a name="{i}" id="{i}"></a>\n<h3 class="title_c">{t}</h3>\n'
def h4(t): return f'<h4 class="kgs-h4">{t}</h4>\n'
def p(*x): return ''.join(f'<p>{y}</p>\n' for y in x)
def frame(*x): return '<div class="kgs-frame">' + ''.join(f'<span>{y}</span>' for y in x) + '</div>\n'
def more(h, t='詳しくはこちらから'): return f'<a class="kgs-more" href="{h}">{t}</a>\n'
def logo(n, alt): return f'<div class="kgs-lg"><img src="img/pay-{n}.jpg" alt="{alt}"></div>\n'
rows = [('manner3', 'クレジットカード'), ('manner1', '銀行振込'), ('manner4', 'コンビニ払い'), ('paypay', 'PayPay払い'), ('amazonpay', 'Amazon Pay'), ('rakutenpay', '楽天Pay'),
        ('manner5', 'エクセル・FAX・お電話でご注文の場合'), ('manner6', '領収書の発行について')]
P = ('<div id="menuwrap" class="kgs-pay">\n<div id="menumokuji">お支払い方法の一覧</div>\n<div id="menu_left">\n<ul>\n'
     + ''.join(f'<li class="kgs-l1 kgs-solo{" kgs-last" if i == len(rows) - 1 else ""}"><a href="#{a}"><span class="kgs-no"></span><span class="kgs-lb">{t}</span></a></li>\n' for i, (a, t) in enumerate(rows))
     + '</ul>\n</div>\n<div style="clear: both;"></div>\n</div>\n')
P += h3('manner3', 'クレジットカード') + '<div class="kgs-lg kgs-lgw"><img src="img/pay-card.jpg" alt="VISA、Mastercard、Diners Club、American Express、JCB"></div>\n'
P += p('当店では、VISA、MASTER、DINERS、AMEX、JCBの各カードがご利用いただけます。', '※分割払い・リボ払いもご利用可能となっております。')
P += h4('セキュリティ') + p('お客様に安心してご利用いただくために、クレジットカード番号の入力画面では暗号化（SSL）を行っており、高いセキュリティを保っておりますので安心してご利用ください。',
                      'また当店でお客様のクレジットカード情報が保存される事はございません。') + more('https://cart.shopserve.jp/anshin/index.html') + UP
P += h3('manner1', '銀行振込') + h4('ご入金について') + p('ご注文後にメールにてお振り込みの案内をさせて頂きますのでそちらをご確認ください。')
P += frame('※<b>振込手数料は、お客様にてご負担</b>くださいますようお願いいたします。')
P += '<a name="manner2" id="manner2"></a>\n' + h4('<span class="kgs-nb">銀行振込でお得な</span><span class="kgs-nb">キャッシュバックキャンペーン</span>') + more(H + '/hpgen/HPB/entries/7.html#cashback1') + UP
P += h3('manner4', 'コンビニ払い')
P += '<div class="kgs-lgs">\n' + ''.join(f'<div><b>{t}</b><img src="img/pay-{n}.jpg" alt="{a}"></div>\n' for t, n, a in (
    ('コンビニ（番号端末式）', 'cvs', 'ローソン、ファミリーマート、ミニストップ、デイリーヤマザキ'),
    ('銀行ATM', 'atm', '三菱UFJ銀行、みずほ銀行、三井住友銀行、ちばぎん、りそな銀行、埼玉りそな銀行'),
    ('ネットバンキング他', 'net', 'PayPay銀行、auじぶん銀行、ペイジー、住信SBIネット銀行、楽天銀行、WALLET'))) + '</div>\n'
P += frame('<b>注文日を含む６日以内</b>にお支払いください。', 'ご入金を確認次第、商品の発送手続きを開始いたします。')
P += '<ul class="kgs-list">\n<li><i class="kgs-m">◇</i>コンビニの専用端末でのお支払いについて、<span class="kgs-nb">30万円以上</span>は銀行ATM、ネットバンクをご利用ください。</li>\n<li><i class="kgs-m">◇</i>セブンイレブンはご利用いただけません。</li>\n</ul>\n'
P += more('https://cart6.shopserve.jp/shiharai/index.html', '手順はこちらから') + UP
P += h3('paypay', 'PayPay払い') + logo('paypay', 'PayPay') + p('普段お使いのPayPayで、スムーズにお支払いいただけます。') + UP
P += h3('amazonpay', 'Amazon Pay') + logo('amazonpay', 'Amazon Pay') + p('Amazonアカウントにご登録のお届け先やお支払い情報を利用して、簡単・スムーズにお買い物いただけます。',
     '住所やクレジットカード情報を入力する手間が省け、普段のAmazonでのお買い物と同じように、便利にご利用いただけます。') + UP
P += h3('rakutenpay', '楽天Pay') + logo('rakutenpay', '楽天Pay') + p('楽天会員IDにご登録のお支払い情報を利用して、簡単・スムーズにお買い物いただけます。',
     'クレジットカード情報を改めて入力する必要がなく、お持ちの楽天ポイントもご利用いただけます。楽天カードでのお支払いの場合、楽天ポイントも貯まり、お得にお買い物をお楽しみいただけます。') + UP
# エクセル・FAX・お電話、領収書：今の見本の文章のまま（コンビニでの印刷方法だけ外す）
old = open('src/body_entries3_v2.html', encoding='utf-8').read()
tail = old[old.index('<a name="manner5"'):]
a = tail.index('<h4 class="kgs-h4">コンビニでの領収書の印刷方法</h4>'); b = tail.rindex('<div class="kgs-up"')
P += tail[:a] + tail[b:tail.rindex('</div>')]

# 送料：送料無料のカード
S = build_h.S
o = '<p>商品名に【送料無料】と記載</p><p class="kgs-sp">2,600円<span>（税抜）</span><strong>以上で送料無料</strong></p>'
assert S.count(o) == 1
S = S.replace(o, '<p>商品名に【送料無料】がついた商品は</p><p class="kgs-sp">1点から<strong>送料無料</strong></p>')
assert '2,600' not in S

if __name__ == '__main__':
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    css, js = rd('kgs.css'), rd('kgs.js')
    build_b.BUILD = BUILD
    for x in (P, S):
        for tg in ('div', 'a', 'p', 'h3', 'h4', 'b', 'ul', 'li', 'i', 'span', 'strong', 'dl', 'dt', 'dd', 'table'):
            assert len(re.findall(r'<%s\b' % tg, x)) == len(re.findall(r'</%s>' % tg, x)), tg
    for n, out, cls, sp in ((3, 'oshiharai5', 'kgs-payn', P), (42, 'soryo5', 'kgs-ship', S)):
        from bs4 import BeautifulSoup
        body = f'<div class="free kgs {cls}">\n<div class="kgs-pconly">\n' + (str(BeautifulSoup(orig(f'e{n}.html'), 'html.parser')) if n == 3 else orig(f'e{n}.html')) + '\n</div>\n<div class="kgs-sponly" style="display:none">\n' + sp + '</div>\n</div>\n'
        page(f'e{n}.html', out + '.html', '"kg-sub","kg-free"', body, css, js)
        open(f'src/body_entries{n}.html', 'w', encoding='utf-8').write(body)
