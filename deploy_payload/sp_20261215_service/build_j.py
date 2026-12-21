# 先方の 2026-12-21 15:16・15:24・16:14 の指示を反映した見本（build_j.py）
#   card4.html     … entries/33 メッセージカード：のし・挨拶状のページと同じ形（画像 → 名前 → 用途・金額・のし上の表）
#   cashback4.html … entries/7  キャッシュバック：画像 60227917〜60227919 の形、上部に大口のお客様へのメッセージ（60227920 のような和紙の地に明朝・中央ぞろえ）
#   ほかの16ページ … 左右に動かない指定（fix_x.css）を足した版を、番号を1つ上げた別名で作る
# 割引率の表（image/info/cashback.jpg）は画像の中の数字を文字の表にした。
# 使い方：作業フォルダ（本番の生HTML e33/e7.html と、src＝このフォルダ）で python3 src/build_j.py <リポジトリの sp フォルダ>
import re, sys
sys.path.insert(0, 'src')
from bs4 import BeautifulSoup
import build_b
from build_b import page
from build_c import orig, toc
from build_g import I, H, E
BUILD = 'kgs-sample 2026-12-21 design-j'
UP = '<div class="kgs-up" align="right" style="margin-bottom: 10px;"><a href="#">ページトップへ</a></div>\n'

# ---------- メッセージカード（entries/33） ----------
def l1(a, n, t, c=''): return f'<li class="kgs-l1{c}"><a href="#{a}"><span class="kgs-no" data-n="{n}">{n}．</span><span class="kgs-lb">{t}</span></a></li>\n'
CARDS = [('mcard2', '（１）', 'お見舞い用', 'mimai', '御見舞い用', '故人の療養中にお見舞いをいただいた方へのお礼に。', '頂いた金額の半分程度', '御見舞御礼、志、満中陰志など'),
         ('mcard3', '（２）', '供花用', 'kyoka', '供花用', '通夜・葬儀で供花を贈ってくださった方へのお礼に。', 'いただいた金額の3分の1〜半分程度', '志、粗供養、満中陰志など'),
         ('mcard4', '（３）', '御供物用', 'kumotsu', '御供物用', '通夜・葬儀でお供物を贈ってくださった方へのお礼に。', 'いただいた金額の3分の1〜半分程度', '志、粗供養、満中陰志など'),
         ('mcard5', '（４）', '弔電用', 'choden', '弔電用', '葬儀で弔電を送ってくださった方へのお礼に。', '弔電のお返しは、基本的には必要ないとされていますがお返しをする場合もございます。', '志、満中陰志、粗供養など')]
C = '<div id="menuwrap">\n<div id="menumokuji">目次</div>\n<div id="menu_left">\n<ul>\n' + l1('mcard1', 1, 'メッセージカードの無料サービスについて')
C += ''.join(f'<li class="kgs-l2"><a href="#{a}">{n}{t}</a></li>\n' for a, n, t, *_ in CARDS) + l1('mcard6', 2, 'ご利用方法', ' kgs-solo kgs-last')
C += '</ul>\n</div>\n<div style="clear: both;"></div>\n</div>\n'
C += ('<div class="kgs-intro">\n<a id="mcard1" name="mcard1"></a>\n<h3 class="m_choden">１．メッセージカードの無料サービスについて</h3>\n'
      '<p class="kgs-sub">当店で商品をご購入いただいた場合、商品1個につき1枚メッセージカードを<span class="kgs-nb">無料でお付けいたします。</span></p>\n'
      '<p>お見舞い用、供花用、弔電用、御供用をご用意しております。ご希望のメッセージカードをご指定ください。</p>\n'
      '<p>メッセージカードの大きさはいずれもハガキサイズで、縦14.8×横10cmです。</p>\n</div>\n')
C += f'<p>お葬式や通夜、法要の際にいただいた<a href="{E(31)}">香典に対する挨拶状・お礼状はこちら</a>でご案内しております。</p>\n'
for a, n, t, im, alt, use, amt, nosi in CARDS:
    C += (f'<div class="kgs-item">\n<a id="{a}" name="{a}"></a>\n<h4 class="m_choden2">{n}{t}</h4>\n'
          f'<a class="kgs-fig kgs-card" href="/pic-labo/card_{im}.png" target="_blank" title="{alt}メッセージカード"><img alt="{alt}メッセージカード" src="/pic-labo/card_{im}.png"></a>\n'
          f'<table class="kgs-spec"><tbody><tr><th>用途</th><td>{use}</td></tr><tr><th>金額</th><td>{amt}</td></tr><tr><th>のし上</th><td>{nosi}</td></tr></tbody></table>\n</div>\n')
C += UP + '<a id="mcard6" name="mcard6"></a>\n<h3 class="m_choden">２．ご利用方法</h3>\n<p>レジ画面のお届け先の備考欄かエクセル注文書の備考欄にご指定ください。</p>\n'
C += '<div class="kgs-frame"><span>※文面の変更はお受けしておりません。予めご了承くださいませ。</span><span>※デザインが変わる場合がございます。</span></div>\n' + UP

# ---------- キャッシュバック（entries/7） ----------
BANK = '<path d="M3 9.5 12 4l9 5.5zM5 9.5V18M9.5 9.5V18M14.5 9.5V18M19 9.5V18M3.5 18.2h17M2.5 20.8h19"/>'
CART = '<path d="M2.5 4.5h2.6l2.3 10.6h10.4L20.5 7.5H6"/><circle cx="9" cy="18.8" r="1.4"/><circle cx="16.5" cy="18.8" r="1.4"/>'
MAIL = '<rect x="3" y="5.5" width="18" height="13" rx="1.2"/><path d="m3.5 6.5 8.5 7 8.5-7"/>'
CALC = '<rect x="5.5" y="3" width="13" height="18" rx="1.2"/><path d="M8.5 6h7v3h-7zM8.7 12.5h.1M12 12.5h.1M15.3 12.5h.1M8.7 15.3h.1M12 15.3h.1M15.3 15.3h.1M8.7 18h.1M12 18h.1M15.3 18h.1"/>'
CARD = '<rect x="2.5" y="5" width="19" height="14" rx="1.6"/><path d="M2.5 9.5h19M6 15h4"/>'
WARN = '<path d="M12 4 2.8 20h18.4zM12 10v5M12 17.4v.1"/>'
def st(a, t): return f'<a id="{a}" name="{a}"></a>\n<h3 class="kgx-st">{t}</h3>\n'
def flow(ic, head, rows, txt):
    li = '<li class="kgx-ar" aria-hidden="true">›</li>\n'.join(f'<li><span>{I(d)}</span>{t}</li>\n' for d, t in rows)
    return f'<div class="kgx-pw"><b>{I(ic)}{head}</b>\n<ol>\n{li}</ol>\n<p>{txt}</p></div>\n'
K = toc([('cashback1', '<span class="kgs-nb">銀行振込キャッシュバック</span><wbr><span class="kgs-nb">キャンペーン</span>'), ('cashback2', 'さらに最大５％OFF！大口キャッシュバックキャンペーン'), ('cashback3', 'キャッシュバック適用にあたってのご注意')])
K += ('<div class="kgs-intro kgs-msg">\n<p class="kgs-lead"><b><span>感謝を贈るお客様へ、</span><span>当店からも感謝を込めて。</span></b></p>\n'
      '<p class="kgs-sub"><span class="kgs-nb">業界トップクラスのサービスを</span><br><span class="kgs-nb">自信を持ってご提供。</span></p>\n'
      '<p>大口のご注文をいただくお客様へ、感謝の気持ちを込めて、特別なキャッシュバックサービスをご用意しております。</p>\n'
      '<p>大切な方々への感謝をお届けするお手伝いとして、ご注文金額に応じたお値引きにより、お客様のご負担を少しでも軽減できればと考えております。</p>\n</div>\n')
K += st('cashback1', '<span class="kgs-nb">１．銀行振込キャッシュバック</span><br><span class="kgs-nb">キャンペーン</span>') + '<div class="kgx-sec">\n'
K += f'<div class="kgx-cb1">{I(BANK)}<b>銀行振込をご利用のお客様</b><p>30,000円 <small>（税抜）以上</small></p><i aria-hidden="true">↓</i><div><strong>1,000円</strong><span>キャッシュバック</span></div><small>※1回のご注文につき適用されます。</small></div>\n'
K += f'<div class="kgx-ml">{I(MAIL)}<span>割引後のお支払い金額は、ご注文後に当店からメールにてご案内いたします。</span></div>\n</div>\n'
K += st('cashback2', '２．<span class="kgs-nb">さらに最大５％OFF！</span><span class="kgs-nb">大口キャッシュバック</span><span class="kgs-nb">キャンペーン</span>') + '<div class="kgx-sec">\n'
K += '<p>以下の商品代金（消費税別）をお買い上げいただいた場合、さらにキャッシュバックいたします。</p>\n'
K += '<table class="kgx-rt"><thead><tr><th>お買い求め金額</th><th>割引率</th><th>お値引き額</th></tr></thead><tbody>'
K += ''.join(f'<tr><th>{a}万円<small>以上</small></th><td class="kgx-of"><b>{p}</b>％OFF</td><td>{y}円<small>以上</small></td></tr>' for a, p, y in ((10, 1, '1,000'), (20, 2, '4,000'), (30, 3, '9,000'), (40, 4, '16,000'), (50, 5, '25,000'))) + '</tbody></table>\n'
K += '<p class="kgs-small">※銀行振込・クレジット・郵振でお支払いのお客様限定</p>\n'
K += '<h4 class="kgx-lb">お支払い方法別のご利用方法</h4>\n'
K += flow(BANK, '銀行振込のお客様', ((CART, 'ご注文確定'), (MAIL, '<span class="kgx-nw">割引金額の</span><wbr><span class="kgx-nw">ご案内</span>'), (BANK, '銀行振込')), 'キャッシュバック適用後の金額をご案内いたします。その金額をお振込みください。')
K += flow(CARD, 'クレジットカードのお客様', ((CART, 'ご注文確定'), (CALC, '決済金額の変更'), (CARD, '割引後のご請求')), '当店にてカード決済金額を変更いたします。変更後の金額はメールやご利用明細でご確認ください。') + '</div>\n'
K += st('cashback3', '３．<span class="kgs-nb">キャッシュバック適用に</span><span class="kgs-nb">あたってのご注意</span>') + '<div class="kgx-sec">\n'
K += f'<div class="kgx-al">{I(WARN)}ご注文・お支払い前にご確認ください。</div>\n'
for i, (t, x) in enumerate((('お振込み前のご確認', '自動返信メールではなく、当店から個別にご案内する割引後の金額をお振込みください。'),
                            ('割引前の金額をお振込みされた場合', '1週間以内に返金先の口座情報をご連絡ください。振込手数料を差し引いた金額をご返金いたします。'),
                            ('複数回に分けてご注文された場合', '合計金額に適用されるわけではございませんので、なるべくまとめてご購入ください。'))):
    K += f'<div class="kgx-ck"><b><i>{i+1:02d}</i><span>{t}</span></b><p>{x}</p></div>\n'
K += f'<p>お届け先が多い場合は、<a href="{E(224)}">簡単にご注文いただける方法</a>を複数ご用意しておりますので、お好みの方法でご注文ください。ご注文にあたりご不明点がございましたらお気軽にご連絡ください。</p>\n'
K += f'<div class="kgs-mid"><a href="tel:0120994527"><img alt="お電話でのお問い合わせ" src="{H}/pic-labo/header_shop_phone_side.png"></a></div>\n</div>\n' + UP

# ---------- ほかのページ：本文はそのまま、CSSだけ新しくした別名 ----------
BUMP = {'aisatsu8': 'aisatsu9', 'noshi7': 'noshi8', 'oshiharai5': 'oshiharai6', 'koe5': 'koe6', 'chumon3': 'chumon4', 'nagare5': 'nagare6', 'fukusu3': 'fukusu4', 'faq3': 'faq4', 'tokucho3': 'tokucho4',
        'tesage5': 'tesage6', 'soryo5': 'soryo6', 'jiyubun5': 'jiyubun6', 'mochu3': 'mochu4', 'tokuten4': 'tokuten5', 'point4': 'point5', 'houjin3': 'houjin4'}

if __name__ == '__main__':
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    css, js, fx = rd('kgs.css'), rd('kgs.js'), rd('fix_x.css')
    build_b.BUILD = BUILD
    for x in (C, K):
        for tg in ('div', 'a', 'p', 'h3', 'h4', 'b', 'i', 'ol', 'ul', 'li', 'span', 'strong', 'small', 'table', 'tr', 'td', 'th', 'svg'):
            assert len(re.findall(r'<%s\b' % tg, x)) == len(re.findall(r'</%s>' % tg, x)), tg
    for n, out, cls, sp in ((33, 'card4', '', C), (7, 'cashback4', ' kgx kgs-cb', K)):
        body = '<div class="free kgs">\n<div class="kgs-pconly">\n' + str(BeautifulSoup(orig(f'e{n}.html'), 'html.parser')) + f'\n</div>\n<div class="kgs-sponly{cls}" style="display:none">\n' + sp + '</div>\n</div>\n'
        page(f'e{n}.html', out + '.html', '"kg-sub","kg-free"', body, css, js)
        open(f'src/body_entries{n}.html', 'w', encoding='utf-8').write(body)
    d = sys.argv[1]
    for a, b in BUMP.items():
        t = open(f'{d}/{a}.html', encoding='utf-8').read()
        s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); assert e < t.index('<!-- kg-service end -->')
        assert fx not in t
        t = t[:e] + fx + t[e:]
        t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} {b} -->', t, count=1); assert k == 1
        open(b + '.html', 'w', encoding='utf-8').write(t)
    print('ほか', len(BUMP), 'ページ')
