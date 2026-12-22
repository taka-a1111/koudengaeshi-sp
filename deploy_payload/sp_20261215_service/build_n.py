# 先方の 2026-12-22 21:43〜23:32 の指示を反映した見本（build_n.py）
#   cashback8（7）見出しと目次・支払い方法別の案内の形・割引率の表を支給画像 60243331 に
#   chumon7（8）帯の文字・手順の枠を同じ高さに・カードとボタンを目次に・囲みの左の線をなくす
#   nagare9（2）上に支給画像 60243746・カードを 60243748 の形に・Excelのイラスト 60243747
#   noshi11（29）備考をよくあるご質問と同じ開閉の形に（文章は先方の原稿）
#   tokuten7（233）カード4つと電話番号の欄を削除（上に置く画像は届いていないので、届いたら足す）
# 1つ前の見本と body_entries*.html のスマホ側だけを書き換える。使い方：python3 build_n.py（先に kgs.css へ n_add.css を足しておく）
import re
from build_l import one, sp_only, D, SP
from build_m import cards, CART, FAX, TEL, E as ENT
BUILD = 'kgs-sample 2026-12-23 design-n'
V = 'https://koudengaeshi-sp.vercel.app/sp/img/'
CARD = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="5" width="19" height="14" rx="1.6"/><path d="M2.5 9.5h19M6 15h4"/></svg>'
def toc(x): return '<div id="menuwrap">\n<div id="menumokuji">目次</div>\n<div id="menu_left">\n<ul>\n' + ''.join(f'<li class="kgs-l1 kgs-solo{" kgs-last" if i == len(x) - 1 else ""}"><a href="#{h}"><span class="kgs-no" data-n="{i+1}">{i+1}．</span><span class="kgs-lb">{t}</span></a></li>\n' for i, (h, t) in enumerate(x)) + '</ul>\n</div>\n<div style="clear: both;"></div>\n</div>\n'

def cashback(t):
    def f(s):
        s = one(s, '<span class="kgs-lb">銀行振込キャッシュバック<br>キャンペーン</span>', '<span class="kgs-lb kgn-1l">銀行振込キャッシュバック</span>')
        s = one(s, '<span class="kgs-lb">さらに最大５％OFF！大口キャッシュバック<br>キャンペーン</span>', '<span class="kgs-lb kgn-1l">最大5%OFF！大口キャッシュバック</span>')
        s = one(s, '<h3 class="kgx-st"><span class="kgs-nb">１．銀行振込キャッシュバック</span><br><span class="kgs-nb">キャンペーン</span></h3>', '<h3 class="kgx-st">１．銀行振込キャッシュバック</h3>')
        s = one(s, '<h3 class="kgx-st">２．<span class="kgs-nb">さらに最大５％OFF！</span><span class="kgs-nb">大口キャッシュバック</span><span class="kgs-nb">キャンペーン</span></h3>', '<h3 class="kgx-st">２．<span class="kgs-nb">最大5%OFF！</span><span class="kgs-nb">大口キャッシュバック</span></h3>')
        s = one(s, r'<table class="kgx-rt">.*?</table>', f'<div class="kgn-img"><img src="{V}cashback-table.jpg" width="1440" height="1020" alt="キャッシュバックキャンペーン 最大5%。銀行振込・クレジット・郵振でお支払いのお客様限定。10万円以上お買い求めで1%OFF（1,000円以上値引き）、20万円以上で2%OFF（4,000円以上値引き）、30万円以上で3%OFF（9,000円以上値引き）、40万円以上で4%OFF（16,000円以上値引き）、50万円以上で5%OFF（25,000円以上値引き）"></div>', True)
        s = one(s, '<h4 class="kgx-lb">お支払い方法別のご利用方法</h4>', f'<h4 class="kgx-lb kgn-lb">{CARD}お支払い方法別のご利用方法</h4>')
        for i, n in enumerate(('銀行振込のお客様', 'クレジットカードのお客様')):
            s = one(s, r'<div class="kgx-pw"><b><svg(?:(?!</svg>).)*</svg>' + n + '</b>', f'<div class="kgx-pw"><b class="kgn-no"><i>0{i+1}</i><span>{n}</span></b>', True)
        return s
    return sp_only(t, f)

BAND = '<script>(function(){try{if(!matchMedia("(max-width:768px)").matches)return;var a=document.querySelector("#Journal article>h2 a");if(a)a.textContent="選べる4種のご注文方法";}catch(e){}})();</script>\n'
def chumon(t):
    def f(s):
        h = re.match(r'<div class="kgs-sponly[^"]*" style="display:none">\n', s)[0]; s = h + BAND + s[len(h):]
        s = one(s, r'<div class="kgm-cd">.*?コンビニ支払いに対応しています。</p>\n', toc([('cart', '当サイトよりご注文'), ('excel', 'Excelでご注文'), ('fax', 'FAXでご注文'), ('tel', 'お電話でご注文')]), True)
        s, n = re.subn('<ol class="kgl-st">', '<ol class="kgl-st kgn-eq">', s); assert n == 3, n
        s, n = re.subn('>注文方法一覧へ</a>', '>目次へ</a>', s); assert n == 4, n
        return one(s, '<div class="kgs-note">', '<div class="kgs-note kgn-nl">')
    return sp_only(t, f)

def nagare(t):
    def f(s):
        h = re.match(r'<div class="kgs-sponly[^"]*" style="display:none">\n', s)[0]
        s = h + f'<div class="kgm-hero"><img src="{V}nagare-anshin.jpg" width="1440" height="909" alt="安心・安全のアフターサービス。大切な贈り物を、確かな安心とともに。ご注文から商品のお届け完了まで、専門スタッフが責任を持ってサポート。最後のお一人様までお届け状況を確認し、お客様にお届け完了のご報告をいたします。"></div>\n' + s[len(h):]
        c = cards([(k, a, b, d) for k, a, b, d in (('cart', 'カートでご注文', CART, 'サイトから簡単注文'), ('excel', 'Excelでご注文', '', '複数配送・大量注文に'), ('fax', 'FAXでご注文', FAX, '手書きで簡単注文'), ('tel', 'お電話でご注文', TEL, '専門スタッフが対応'))])
        c = c.replace('<a href="#', f'<a href="{ENT}8.html#').replace('<svg viewBox="0 0 24 24" aria-hidden="true"></svg>', f'<img src="{V}icon-excel.png" width="64" height="64" alt="">'); assert c.count('icon-excel') == 1
        return one(s, r'<div class="kgx-mg">.*?</div>\n</div>\n', c, True)
    return sp_only(t, f)

FQ = [('包装の形態について', ['通常は内のし（包装紙の内側）にてお仕立ていたします。外のしをご希望の場合は、ご注文時に通信欄へご記入ください。', '※先様への直接配送は、内のしのみとなります。', '化粧箱に挨拶状を添え、のしをかけた上から丁寧に包装いたします。']),
      ('お届け時の包装形態について', ['1個の場合：包装紙の上に宛名ラベルを貼付してお届けします。', '2個以上の場合：緩衝材とともにダンボールにお入れしてお届けします。', '手渡し用の商品は、厚手の紙袋による二重包装も承ります。ご希望の場合は通信欄へご記入ください。', '<a class="kgs-in" href="' + ENT + '36.html">手提げ袋</a>は、ご購入点数分まで無料でご用意いたします。カート内で必要枚数をご指定ください。']),
      ('のし・包装紙の追加について', ['商品にお付けする分は無料です。追加分は、のし・包装紙1セットにつき330円（税込）で承ります。'])]
def noshi(t):
    m = re.findall(r'<div class="kgs-acc">\n<a id="nosi6" name="nosi6"></a>.*?</div>\n</div>\n(?=<div class="kgs-up")', t, re.S); assert len(m) == 1, len(m)
    new = ('<div class="kgs-pconly">\n' + m[0] + '</div>\n<div class="kgs-sponly" style="display:none">\n<a id="nosi6" name="nosi6"></a>\n<h3 class="m_choden">６．のし・包装紙に関する備考</h3>\n<div class="kgs-faq kgn-fq">\n<dl>\n'
           + ''.join(f'<dt>{q}</dt>\n<dd>' + ''.join(f'<p>{x}</p>' for x in a) + '</dd>\n' for q, a in FQ) + '</dl>\n</div>\n<p class="kgn-ct">一品一品、心を込めて丁寧にお仕立ていたします。</p>\n</div>\n')
    return one(t, m[0], new)

def tokuten(t):
    def f(s):
        s = one(s, r'<div class="kgx-mg">.*?</div>\n</div>\n', '', True)
        return one(s, '<hr><p>大口注文・複数配送のご相談</p><a href="tel:0120994527">0120-994-527</a><p class="kgx-sub">受付時間：平日9:00〜17:00</p>', '')
    return sp_only(t, f)

JOBS = [(7, 'cashback7', 'cashback8', cashback, 4), (8, 'chumon6', 'chumon7', chumon, 4), (2, 'nagare8', 'nagare9', nagare, 4), (29, 'noshi10', 'noshi11', noshi, 6), (233, 'tokuten6', 'tokuten7', tokuten, 2)]
if __name__ == '__main__':
    rd = lambda p: open(p, encoding='utf-8').read()
    N = rd(f'{D}/n_add.css'); assert N.strip() in rd(f'{D}/kgs.css')
    for n, a, b, f, v in JOBS:
        t = rd(f'{SP}/{a}.html'); i = t.index('<div class="free'); j = t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i)
        t = t[:i] + f(t[i:j]) + t[j:]
        s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); assert e < t.index('<!-- kg-service end -->')
        t = t[:e] + N + t[e:]
        t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} {b} -->', t, count=1); assert k == 1, b
        y = f(rd(f'{D}/body_entries{n}_v{v}.html')); open(f'{D}/body_entries{n}.html', 'w', encoding='utf-8').write(y)
        for tg in ('div', 'ol', 'ul', 'li', 'span', 'svg', 'b', 'i', 'p', 'a', 'dl', 'dt', 'dd', 'h3', 'h4'):
            o, c = len(re.findall(r'<%s\b' % tg, y)), len(re.findall(r'</%s>' % tg, y))
            if o != c: print('タグの数', b, tg, o, c)
        open(f'{SP}/{b}.html', 'w', encoding='utf-8').write(t); print(b, end=' ')
