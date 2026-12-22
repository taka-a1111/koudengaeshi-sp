# 先方の 2026-12-22 15:52〜16:43 の指示を反映した見本（build_m.py）
#   全ページ：大見出しを 60239425 の形（ダークグレーの帯・白い太字・中央）に統一。口コミ koe6 は大見出しがないので版を上げない
#   jiyubun7（232）帯の下に画像 60239656・「無料」を金茶色・「通常の挨拶状はこちらから」のボタン
#   chumon6（8）カードを 60240014 の形に・冒頭の文を削除・複数配送とExcelのボタン／fukusu5（224）4種のご注文方法と同じ部品で作り直し
#   houjin5（60）見出しの紫のアイコンと頭の全角空白をスマホだけ隠す
# build_l.py と同じく、1つ前の見本と body_entries*.html の両方のスマホ側だけを書き換える。使い方：python3 build_m.py（先に kgs.css へ m_add.css を足しておく）
import re, os
from build_l import I, one, sp_only, D, SP, XLS, PDF, DL, EXT, PRT, MAIL, BOX, WARN
BUILD = 'kgs-sample 2026-12-22 design-m'
H = 'https://koudengaesi-e-shop.net'
E = H + '/hpgen/HPB/entries/'
CART = '<path d="M2.500 4h3l3 11.500h10L21.500 7H6.300"/><circle cx="9.500" cy="19" r="1.500"/><circle cx="17.500" cy="19" r="1.500"/>'
TBL = '<rect x="3.500" y="3.500" width="17" height="17" rx="2"/><path d="M3.500 9.300h17M9.700 3.500v17M15.200 9.300v11.200M3.500 15h17"/>'
FAX = '<path d="M7 8.500v-5h10v5M7 17H5a1.500 1.500 0 0 1-1.500-1.500V10A1.500 1.500 0 0 1 5 8.500h14a1.500 1.500 0 0 1 1.500 1.500v5.500A1.500 1.500 0 0 1 19 17h-2M7 13.500h10v7H7zM15.500 11h2"/>'
TEL = '<path d="M7.200 3.500 4.500 5c-1 .7-1.300 1.800-1 3.200 1.200 6 6.300 11.100 12.300 12.300 1.400.3 2.500 0 3.200-1l1.500-2.700-4.500-3-2.200 1.800c-2-1-3.700-2.700-4.700-4.700L10.900 8.700z"/>'
LIST = '<path d="M5.500 3.500h9l4 4v13h-13zM14.500 3.500v4h4M8.500 11.500h7M8.500 14.500h7M8.500 17.500h4"/>'
DN = '<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M7 2v10M3 8.300 7 12l4-3.700"/></svg>'
def cards(x): return '<div class="kgm-cd">\n' + ''.join(f'<a href="#{h}"><b><i>0{i+1}</i><span>{t}</span></b><svg viewBox="0 0 24 24" aria-hidden="true">{s}</svg><small>{c}</small><em>詳しく見る{DN}</em></a>\n' for i, (h, t, s, c) in enumerate(x)) + '</div>\n'
def go(u, t, w=''): return f'<a class="kgl-go{w}" href="{u}">{t}</a>'
def st(x): return '<ol class="kgl-st">\n' + ''.join(f'<li><i>0{i+1}</i><span>{t}</span></li>\n' for i, t in enumerate(x)) + '</ol>\n'

def jiyubun(t):
    def f(s):
        s = one(s, r'(<div class="kgs-sponly[^"]*" style="display:none">\n)', re.search(r'<div class="kgs-sponly[^"]*" style="display:none">\n', s)[0] +
                '<div class="kgm-hero"><img src="https://koudengaeshi-sp.vercel.app/sp/img/jiyubun-omoi.jpg" width="1440" height="911" alt="想いを紡ぐ 完全自由文挨拶状。大切な方への想いと、感謝の気持ちを込めて。定型文では伝えきれないお客様の想いを、世界に一つだけのオリジナル挨拶状に。お客様のお言葉を大切に、一枚一枚、心を込めてお仕立ていたします。"></div>\n', True)
        s = one(s, '<p class="kgx-free">', '<p class="kgx-free kgm-gd">')
        return one(s, r'<div class="kgx-note kgx-out"><b>通常の無料挨拶状も.*?もございます。</div>\n', go(E + '31.html', '通常の挨拶状はこちらから') + '\n', True)
    return sp_only(t, f)

def chumon(t):
    def f(s):
        s = one(s, '<p>香典返しe-shopでは、カート・Excel・FAX・お電話の4つの方法でご注文を承ります。ご都合に合わせてお選びください。</p>\n', '')
        s = one(s, r'<div class="kgs-methods">.*?</div>\n(?=<div class="kgs-box">)', cards([('cart', 'カートでご注文', CART, 'サイトから簡単注文'), ('excel', 'Excelでご注文', TBL, '複数配送・大量注文に'), ('fax', 'FAXでご注文', FAX, '手書きで簡単注文'), ('tel', 'お電話でご注文', TEL, '専門スタッフが対応')]), True)
        return one(s, r'<div class="kgs-box"><b>複数配送・大量注文も安心</b>.*?</div>\n', f'<div class="kgm-ln">{go(E + "224.html", "複数配送・大量注文はこちらから")}{go(E + "139.html", "Excelの注文方法はこちらから", " kgm-wh")}</div>\n', True)
    return sp_only(t, f)

UP = '<div class="kgs-up" align="right" style="margin-bottom: 10px;"><a href="#kgs-top">注文方法一覧へ</a></div>\n'
def fukusu(t):
    def f(s):
        i = s.index('<div id="menuwrap">'); j = s.rindex('<div class="kgs-up"'); j = s.index('</div>', j) + len('</div>\n')
        new = ('<div class="kgs-hero"><span class="kgs-en">ORDER GUIDE</span><b>複数配送・Excelでのご注文</b><span>複数のお届け先への個別配送も、<br>簡単にご注文いただけます。</span></div>\n<a id="kgs-top" name="kgs-top"></a>\n'
        + cards([('hukusuuatesaki1', 'Excelでご注文', TBL, '複数配送・大量注文に'), ('hukusuuatesaki2', '一覧を送ってご注文', LIST, '紙や画像の一覧でも'), ('hukusuuatesaki3', 'カートでご注文', CART, '最大100か所まで'), ('hukusuuatesaki4', 'FAXでご注文', FAX, '手書きで簡単注文')])
        + '<p class="kgs-small">いずれの注文方法も、銀行振込・ゆうちょ振替・クレジットカード・コンビニ支払いに対応しています。</p>\n'
        # 1 Excel
        '<a id="hukusuuatesaki1" name="hukusuuatesaki1"></a>\n<h3 class="m_choden">１．Excelでご注文</h3>\n'
        '<div class="kgl-pn"><b>複数のお届け先がある方に</b><p>当店のExcel注文用紙なら、複数のご住所やお名前を簡単に入力できます。</p></div>\n'
        + st(['Excel注文用紙を保存', '「②お客様情報の入力」「③お届け先情報の入力」に記入', '商品番号を入力して商品名・価格を確認', '記入済みファイルを保存し、メールに添付して送信'])
        + '<ul class="kgm-ul"><li>のしや挨拶状、包装紙なども併せてご指定いただけます。</li><li>商品番号を入力するだけで合計金額が自動計算されます。</li><li>既にExcelに名前やご住所を作成されている場合は、コピー＆ペーストも可能です。</li></ul>\n'
        f'<a class="kgl-bt kgl-gr" href="{H}/file/order-Excel_kouden.xlsx">{I(XLS)}<span>Excel注文用紙をダウンロード</span>{I(DL)}</a>\n'
        f'<div class="kgl-ct"><b>{I(MAIL)}Excel注文送信先</b><a href="mailto:order@koudengaesi-e-shop.net">order@koudengaesi-e-shop.net</a></div>\n'
        + go(E + '139.html', 'Excelの注文方法はこちらから', ' kgm-wh') + '\n' + UP +
        # 2 一覧
        '<a id="hukusuuatesaki2" name="hukusuuatesaki2"></a>\n<h3 class="m_choden">２．お届け先一覧をメール等でご送付</h3>\n'
        '<div class="kgl-pn"><b>お届け先の一覧をお持ちの方に</b><p>お手元に紙や画像でお届け先の一覧があり、贈りたい商品が決まっている場合は、メールやファックスなどでお送りください。</p></div>\n'
        '<ul class="kgm-ul"><li>のしや挨拶状などその他の情報は、メールやお電話でご連絡いただければ、ご注文をお受けすることが可能です。</li><li>「４．FAXでご注文」のFAX注文用紙に手書きで記入し、撮影した画像をメールでお送りいただいても結構です。</li></ul>\n'
        f'<div class="kgl-ct"><b>{I(MAIL)}メールアドレス</b><a href="mailto:order@koudengaesi-e-shop.net">order@koudengaesi-e-shop.net</a></div>\n'
        f'<div class="kgl-ct"><b>{I(PRT)}FAX番号</b><strong>050-3172-3040</strong></div>\n'
        + go(E + '8.html#tel', 'お電話の注文方法はこちらから', ' kgm-wh') + '\n' + UP +
        # 3 カート
        '<a id="hukusuuatesaki3" name="hukusuuatesaki3"></a>\n<h3 class="m_choden">３．当サイトよりご注文</h3>\n'
        + st(['商品を2個以上選び、「カートに入れる」を押して購入手続きへ進む', '「複数の住所へ送る（最大100か所まで）」にチェックを入れる', '宛先ごとに、ご住所・お名前・<b class="kgm-nb" style="font-weight:inherit">のし・包装紙</b>・挨拶状・差出人などを1件ずつ入力'])
        + f'<div class="kgl-bx"><b>{I(LIST)}アドレス帳が便利です</b><div><p style="margin:0">マイページのアドレス帳に複数のご住所やお名前などを入力しておくと、永久に保存されます。カートでのご購入時に、アドレス帳から宛先を選択できます。</p></div></div>\n'
        + go(E + '8.html#cart', 'カートの注文方法はこちらから', ' kgm-wh') + '\n' + UP +
        # 4 FAX
        '<a id="hukusuuatesaki4" name="hukusuuatesaki4"></a>\n<h3 class="m_choden">４．FAXでご注文</h3>\n'
        '<div class="kgl-pn"><b>手書きで簡単注文</b><p>Excelの操作やインターネットでのご注文が難しい場合は、FAX注文用紙をご利用ください。</p></div>\n'
        + st(['FAX注文用紙を開く', '印刷して必要事項を記入', '当店へFAXを送信'])
        + f'<a class="kgl-bt" href="{H}/file/orderFAX-kouden.pdf">{I(PDF)}<span>FAX注文用紙を開く（PDF）</span>{I(EXT)}</a>\n'
        f'<div class="kgl-ct"><b>{I(PRT)}FAX番号</b><strong>050-3172-3040</strong></div>\n'
        '<ul class="kgm-ul"><li>お届け先の住所やお名前をメモ書きなどでお持ちの場合は、FAX注文用紙で情報を整理しながら記入すると安心です。</li><li>記入後の用紙を撮影し、画像をメールでお送りいただいても結構です。</li></ul>\n'
        + go(E + '8.html#fax', 'FAXの注文方法はこちらから', ' kgm-wh') + '\n'
        '<div class="kgl-pn" style="margin-top:26px"><b>最後の一個まで責任を持ってお届けします</b><p>香典返しe-shopでは一つずつ丁寧に包装を行った上で、最後の一個まで責任を持ってお届け状況を確認し、配送結果をご報告いたします。安心してご依頼ください。</p></div>\n'
        '<div class="kgs-tel"><span class="kgs-en">ORDER &amp; SUPPORT</span><b>お電話でのご注文・ご相談</b><a href="tel:0120994527">0120-994-527</a><span>受付時間　平日 9:00〜17:00</span><span>ご不明点やご注文に不安がある場合は、お気軽にお電話ください。</span></div>\n' + UP)
        return s[:i] + new + s[j:]
    return sp_only(t, f)

def houjin(t):
    t, n = re.subn(r'(<h3 class="houjintitle">(?:<img[^>]*>)?)　', r'\1<span class="kgm-sp">　</span>', t); assert n >= 5, n
    return t
same = lambda t: t
JOBS = [(31, 'aisatsu9', 'aisatsu10', same), (29, 'noshi9', 'noshi10', same), (3, 'oshiharai6', 'oshiharai7', same), (8, 'chumon5', 'chumon6', chumon), (2, 'nagare7', 'nagare8', same), (224, 'fukusu4', 'fukusu5', fukusu), (206, 'faq4', 'faq5', same),
        (231, 'tokucho5', 'tokucho6', same), (36, 'tesage7', 'tesage8', same), (42, 'soryo7', 'soryo8', same), (232, 'jiyubun6', 'jiyubun7', jiyubun), (34, 'mochu5', 'mochu6', same), (233, 'tokuten5', 'tokuten6', same), (7, 'cashback6', 'cashback7', same),
        (227, 'point6', 'point7', same), (33, 'card4', 'card5', same), (60, 'houjin4', 'houjin5', houjin)]
SRC = {8: 3, 224: 1, 232: 3, 60: 1}

if __name__ == '__main__':
    rd = lambda p: open(p, encoding='utf-8').read()
    L, M = rd(f'{D}/l_add.css'), rd(f'{D}/m_add.css'); assert M.strip() in rd(f'{D}/kgs.css')
    for n, a, b, f in JOBS:
        t = rd(f'{SP}/{a}.html'); i = t.index('<div class="free'); j = t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i)
        t = t[:i] + f(t[i:j]) + t[j:]
        s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); assert e < t.index('<!-- kg-service end -->')
        t = t[:e] + ('' if 'ol.kgl-st' in t[s:e] else L) + M + t[e:]
        t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} {b} -->', t, count=1); assert k == 1, b
        if n in SRC:
            y = f(rd(f'{D}/body_entries{n}_v{SRC[n]}.html')); open(f'{D}/body_entries{n}.html', 'w', encoding='utf-8').write(y)
            for tg in ('div', 'ol', 'ul', 'li', 'span', 'svg', 'b', 'i', 'p', 'a', 'strong', 'small', 'em'):
                o, c = len(re.findall(r'<%s\b' % tg, y)), len(re.findall(r'</%s>' % tg, y))
                if o != c: print('タグの数', b, tg, o, c)
        open(f'{SP}/{b}.html', 'w', encoding='utf-8').write(t); print(b, end=' ')
