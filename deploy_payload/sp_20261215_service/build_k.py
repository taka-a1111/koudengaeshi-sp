# 先方の 2026-12-21 20:35・20:36 の指示を反映した見本（build_k.py）
#   tokucho5.html  … entries/231 当店の特徴：先方のデザイン案（60230781「当店の特徴ページ案.html」）の構成と文章。スマホだけ（.kgx.kgs-tk）、PCは今の本文のまま
#   cashback5.html … cashback4 の「業界トップクラスのサービスを」を「充実したサービスを」に変え、目次の1番・2番の改行を直した版
# 案の「画像」の枠 → 今のページの各章の画像。ボタンの仮リンク・見本のURL → 本番のページ。上部の黒い見出しの枠はページ名の金色の帯があるので使わない
# 使い方：作業フォルダ（本番の生HTML e231.html と、src＝このフォルダ）で python3 src/build_k.py <リポジトリの sp フォルダ>
import re, sys
sys.path.insert(0, 'src')
import build_b
from build_b import page
from build_c import orig, toc
from build_g import I, E, st
from bs4 import BeautifulSoup
BUILD = 'kgs-sample 2026-12-21 design-k'
TALK = '<path d="M12 4c5 0 9 3.3 9 7.6s-4 7.6-9 7.6c-1.200 0-2.300-.2-3.300-.5L4 20.500l1.200-3.700C3.800 15.400 3 13.600 3 11.600 3 7.300 7 4 12 4zM8.500 11.700h7"/>'
DOC = '<path d="M6 2.800h8.200L18.500 7v14.200H6zM14 2.800V7.300h4.500M9 11.800h6.500M9 15.500h6.500"/>'
PRT = '<path d="M7 8V3.500h10V8M7 17H3.500V8h17v9H17M7 13.500h10v7H7zM16.800 10.800h.8"/>'
COIN = '<ellipse cx="9.500" cy="5.500" rx="6" ry="2.500"/><path d="M3.500 5.500v9.500c0 1.400 2.700 2.500 6 2.500 1 0 2-.1 2.800-.3M15.500 5.500v6M3.500 8.700c0 1.400 2.700 2.500 6 2.500s6-1.100 6-2.500M3.500 11.900c0 1.400 2.700 2.500 6 2.500 1 0 2-.1 2.800-.3"/><ellipse cx="17" cy="14.500" rx="4" ry="1.800"/><path d="M13 14.500V19c0 1 1.800 1.800 4 1.800s4-.8 4-1.800v-4.500M13 16.800c0 1 1.800 1.800 4 1.800s4-.8 4-1.800"/>'
CAL = '<rect x="3.500" y="5" width="17" height="15.500" rx="1"/><path d="M8 2.800v4M16 2.800v4M3.500 9.800h17M7.500 13.300h1.500M11.300 13.300h1.500M15 13.300h1.500M7.500 16.700h1.500M11.300 16.700h1.500M15 16.700h1.500"/>'
def im(n, t): return f'<div class="kgx-img"><img src="/pic-labo/toutentokucyo-{n}.jpg" alt="{t}"></div>\n'
def wq(*x): return f'<div class="kgx-wq"><b>{I(TALK)}こんなお悩みはありませんか？</b>\n<ul class="kgx-chk">' + ''.join(f'<li><span>{y}</span></li>' for y in x) + '</ul></div>\n'
def lb(t): return f'<h4 class="kgx-lb">{t}</h4>\n'
def p(t): return f'<p>{t}</p>\n'
def go(n, t): return f'<a class="kgx-go" href="{E(n)}">{t}</a>\n'
def bk(h, a, v): return f'<div class="kgx-bk"><b>{h}</b><div><p>{a}</p><strong>{v}</strong><span>キャッシュバック</span></div></div>\n'
S = [('挨拶状の作成について', wq('挨拶状の文面が分からない', '宗教に合った挨拶状を付けたい', '葬儀と法事で文章を変えたい') + lb('宗教・用途に合わせた挨拶状')
      + p('当店では、香典返しや法事のお返しに添える挨拶状を無料で作成いたします。宗教や法要、さまざまなご事情に合わせた文面をご用意しております。') + go(31, '挨拶状の無料作成サービス')),
     ('のし・包装紙について', wq('のしの表書きやマナーが分からない', '連名や旧字体で名前を入れたい', '丁寧に包装してもらえるか心配') + lb('一品一品、丁寧なお仕立て')
      + p('地域や宗教、法要に応じた掛け紙をご用意しております。連名や旧字体にも対応し、専門スタッフが一品ずつ丁寧に包装いたします。') + go(29, 'のし・包装紙の無料サービス')),
     ('手提げ袋について', wq('法要の返礼品を手渡ししたい', '商品に合ったサイズの袋がほしい', '予備の手提げ袋がほしい') + lb('商品に合わせた手提げ袋をご用意')
      + p('ご購入点数分まで、商品サイズに合った手提げ袋を無料でお付けいたします。サイズのご指定や追加のご購入にも対応しております。')
      + '<div class="kgx-pr"><span>追加の手提げ袋</span><b>1枚 110円（税込）</b></div>\n' + go(36, '手提げ袋・紙袋の無料サービス')),
     ('喪中ハガキについて', wq('喪中ハガキの準備方法が分からない', '適切な文面で印刷してほしい', '名前入りの喪中ハガキを作りたい')
      + '<div class="kgx-mo"><b>1回の商品ご購入金額</b><p>100,000円<small>（税抜）以上</small></p><strong>喪中ハガキ無料作成</strong><small>送料を除く商品代金が対象</small></div>\n'
      + f'<div class="kgx-two"><div>{I(DOC)}<span>PDFデータ</span></div><div>{I(PRT)}<span>印刷・お届け</span></div></div>\n'
      + p('ご自宅での印刷用データ、または印刷済みのハガキをご用意いたします。印刷済みのハガキのお届けには別途送料がかかります。') + go(34, '喪中ハガキの無料サービス')),
     ('キャッシュバックについて', wq('銀行振込でお得に購入したい', 'クレジットカードでも割引を利用したい', '香典返しにかかる費用を抑えたい')
      + bk('銀行振込・郵便振替のお客様', '30,000円（税抜）以上のご購入で', '1,000円') + bk('クレジットカードのお客様', '100,000円（税抜）以上のご購入で', '1％')
      + p('お支払い方法やご購入金額に応じた割引をご用意しております。まとめてのご注文で、よりお得にご購入いただけます。') + go(7, 'キャッシュバックキャンペーン')),
     ('ポイント還元について', wq('次回の法要でポイントを使いたい', '追加注文でポイントを利用したい', 'ポイントの有効期限が気になる')
      + f'<div class="kgx-two kgx-ln"><div>{I(COIN)}<span>ポイント還元率</span><strong>1％</strong></div><div>{I(CAL)}<span>有効期限</span><strong>2年間</strong></div></div>\n'
      + p('会員様には次回のお買い物からお使いいただけるポイントを還元いたします。初盆や一周忌など、今後の法要にもご活用いただけます。')
      + '<p class="kgx-nt">※ポイントは商品出荷後に加算されます。</p>\n' + go(227, 'ポイント還元サービス'))]
T = toc([(f'tokucho{i+1}', t) for i, (t, _) in enumerate(S)])
for i, (t, x) in enumerate(S): T += st(f'tokucho{i+1}', f'{i+1}．{t}') + '<div class="kgx-sec">\n' + im(i + 1, t) + x + '</div>\n'
T += '<div class="kgs-up" align="right" style="margin-bottom: 10px;"><a href="#">ページトップへ</a></div>\n'

if __name__ == '__main__':
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    build_b.BUILD = BUILD + ' tokucho5'
    for tg in ('div', 'a', 'p', 'h3', 'h4', 'b', 'ul', 'li', 'span', 'strong', 'small', 'svg'):
        assert len(re.findall(r'<%s\b' % tg, T)) == len(re.findall(r'</%s>' % tg, T)), tg
    body = '<div class="free kgs">\n<div class="kgs-pconly">\n' + str(BeautifulSoup(orig('e231.html'), 'html.parser')) + '\n</div>\n<div class="kgs-sponly kgx kgs-tk" style="display:none">\n' + T + '</div>\n</div>\n'
    page('e231.html', 'tokucho5.html', '"kg-sub","kg-free"', body, rd('kgs.css'), rd('kgs.js'))
    open('src/body_entries231.html', 'w', encoding='utf-8').write(body)
    A, B = '業界トップクラスのサービスを', '充実したサービスを'
    t = open(sys.argv[1] + '/cashback4.html', encoding='utf-8').read(); assert t.count(A) == 1
    # 目次の1番・2番：幅の狭いスマホで枠からはみ出す・「ン」だけ次の行に落ちるのを直す（「キャンペーン」の前で改行）
    def fix(x):
        for a, b in (('<span class="kgs-nb">銀行振込キャッシュバック</span><wbr><span class="kgs-nb">キャンペーン</span></span></a>', '銀行振込キャッシュバック<br>キャンペーン</span></a>'),
                     ('大口キャッシュバックキャンペーン</span></a>', '大口キャッシュバック<br>キャンペーン</span></a>')):
            assert x.count(a) == 1, a; x = x.replace(a, b)
        return x.replace(A, B)
    t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} cashback5 -->', fix(t), count=1); assert k == 1
    open('cashback5.html', 'w', encoding='utf-8').write(t)
    b = rd('body_entries7_v2.html'); assert b.count(A) == 1
    open('src/body_entries7.html', 'w', encoding='utf-8').write(fix(b))
