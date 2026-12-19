# 先方のデザイン案で作り直す4ページと、ご注文の流れの「選べるご注文方法」（2026-12-19 の依頼）
#   jiyubun4.html … entries/232 完全自由文挨拶状（60199114「完全自由文挨拶状案.html」。目次は今の共通デザイン）
#   point4.html   … entries/227 ポイント還元（60199310「ポイント　デザイン案.html」。新規会員登録とマイページのボタンは両方ダークグレー）
#   tesage4.html  … entries/36 手提げ袋（60202215「手提げ袋ページ案.html」）
#   tokuten4.html … entries/233 大口注文の特典（60202273「大口注文ページ案.html」。画像の仮枠には今のページの画像を入れる）
#   nagare5.html  … entries/2 ご注文の流れ（選べるご注文方法を画像 60202296 の2列×2段のカードに）
# ページ名は今の金色の帯で出るので、案の上部の黒い見出しの枠は使わない（送料のページと同じ扱い）。
# PCは今の本文のまま（kgs-pconly）、スマホだけ新しい形（kgs-sponly）。
# 使い方：作業フォルダ（本番の生HTML eN.html と、src＝このフォルダ）で python3 src/build_g.py
import re, sys
from bs4 import BeautifulSoup
sys.path.insert(0, 'src')
import build_b
from build_b import page
from build_c import orig, toc
BUILD = 'kgs-sample 2026-12-19 design-g'
H = 'https://koudengaesi-e-shop.net'
E = lambda n: f'{H}/hpgen/HPB/entries/{n}.html'
I = lambda d, s='': f'<svg class="kgx-i" viewBox="0 0 24 24" aria-hidden="true"{s}>{d}</svg>'
def st(a, t): return f'<a id="{a}" name="{a}"></a>\n<h3 class="kgx-st">{t}</h3>\n'
def sec(*x): return '<div class="kgx-sec">\n' + ''.join(x) + '</div>\n'
def steps(rows, cls='kgx-sep', arrow=True):
    out = []
    for i, (t, x) in enumerate(rows):
        out.append(f'<div class="kgx-step"><div class="kgx-sn"><small>STEP</small><b>{i+1:02d}</b></div><div class="kgx-sb"><b>{t}</b><p>{x}</p></div></div>\n')
    j = '<div class="kgx-arw" aria-hidden="true">⌄</div>\n' if arrow else ''
    return f'<div class="kgx-steps {cls}">\n' + j.join(out) + '</div>\n'
def fee(t, d, k, v): return f'<div class="kgx-fee"><b>{t}</b>' + (f'<p>{d}</p>' if d else '') + f'<div class="kgx-fr"><span>{k}</span><b>{v} <small>税込</small></b></div></div>\n'
# 今の本文は閉じ忘れの div があるページもある（entries/227）ので、閉じてから包む
def wrap(pc_src, sp): return '<div class="free kgs">\n<div class="kgs-pconly">\n' + str(BeautifulSoup(orig(pc_src), 'html.parser')) + '\n</div>\n<div class="kgs-sponly kgx" style="display:none">\n' + sp + '</div>\n</div>\n'

# ---------- 完全自由文挨拶状（entries/232） ----------
CARD = H + '/pic-labo/llimg/card-koden-teikei_2020.jpg'
J = '<div class="kgx-offer"><p class="kgx-cap">1回の商品ご注文金額</p><p class="kgx-amount">100,000円 <small>（税別）以上</small></p><hr><p class="kgx-reg">通常作成料金 3,300円</p><p class="kgx-free">無料<small>で作成いたします</small></p></div>\n'
J += toc([('jiyuu1', '香典返しの完全自由文挨拶状について'), ('jiyuu2', 'ご利用方法'), ('jiyuu3', 'ご利用にあたっての注意点')])
J += st('jiyuu1', '１．香典返しの完全自由文挨拶状について') + sec(
    '<p class="kgx-lead">世界に一つだけの挨拶状を。</p>\n',
    '<p>お世話になった方々へ、感謝の気持ちや故人への想いをご自身の言葉でお伝えいただけます。</p>\n',
    '<div class="kgx-g2">' + ''.join(f'<div class="kgx-fe">{I(d)}{t}</div>' for d, t in (
        ('<path d="m15 5 4 4M4 20l4-1L21 6l-4-4L4 15l-1 6zM10 21h11"/>', '全文オリジナル'),
        ('<path d="M12 7C9 4 5 4 2 5v14c4-1 7-1 10 2 3-3 6-3 10-2V5c-3-1-7-1-10 2zm0 0v14"/>', '宗教・法要問わず対応'),
        ('<path d="M6 9V3h12v6M6 17H3V9h18v8h-3M6 14h12v7H6zM17 12h1"/>', '専用用紙に印刷'),
        ('<path d="M14 2H5v20h14V7zm0 0v5h5M8 14l3 3 5-6"/>', '印刷前の仕上がり確認'))) + '</div>\n',
    '<p>お客様にご用意いただいた文章を、香典返し専用の二つ折りカードに丁寧にレイアウトし、印刷して商品にお添えいたします。</p>\n',
    f'<figure class="kgx-fig"><a class="kgx-card" href="{CARD}"><img src="{CARD}" alt="二つ折りカードタイプの挨拶状"><span>二つ折りカードタイプ</span></a><figcaption>※上記はカードタイプの挨拶状（大）の香典返し定型文の見本です。</figcaption></figure>\n',
    f'<div class="kgx-note kgx-out"><b>通常の無料挨拶状もご用意しております。</b>商品1点からご利用可能な<a href="{E(31)}">定型文・宗教別・お名前入りの挨拶状</a>もございます。</div>\n')
J += st('jiyuu2', '２．ご利用方法') + sec(steps([
    ('ご希望の文章をご提出', 'ご注文時の備考欄またはメールにて、オリジナルの文章をお送りください。'),
    ('挨拶状の作成', 'いただいた文章を専用用紙に合わせて、丁寧にレイアウトいたします。'),
    ('お見本のご確認', '印刷前にPDFをお送りいたします。文章やお名前などをご確認ください。'),
    ('印刷・商品のお届け', '内容の確認後に印刷し、ご注文の商品に挨拶状を添えてお届けいたします。')]),
    '<div class="kgx-note"><b>文章の文字数について</b>美しい仕上がりのため、300文字以内を目安に文章をご用意ください。</div>\n')
J += st('jiyuu3', '３．ご利用にあたっての注意点') + sec(fee('ⓘ　挨拶状の追加について', 'ご注文の商品個数を超える追加分につきましては、下記の料金にて承ります。', '追加挨拶状 1枚につき', '220円'))

# ---------- ポイント還元（entries/227） ----------
COIN = '<ellipse cx="8" cy="5" rx="6" ry="3"/><path d="M2 5v5c0 4 12 4 12 0V5M2 10v5c0 3 8 4 11 2"/><ellipse cx="17" cy="13" rx="5" ry="3"/><path d="M12 13v5c0 4 10 4 10 0v-5"/>'
CART = '<path d="M2 3h3l3 12h11l3-9H6"/><circle cx="9" cy="20" r="1.5"/><circle cx="18" cy="20" r="1.5"/>'
TRUCK = '<path d="M2 4h13v13H2zM15 9h4l3 4v4h-7"/><circle cx="6" cy="18" r="2"/><circle cx="18" cy="18" r="2"/>'
P = toc([('pointreturn1', '貯めたり使ったり！お得なポイント'), ('pointreturn2', '保有ポイントの確認と有効期限'), ('pointreturn3', 'ポイント加算のタイミング'), ('pointreturn4', 'ポイント付与に関するご注意・備考')])
P += '<div class="kgx-offer"><h4>お買い物のたびにお得に</h4><p class="kgx-rate">1% <small>ポイント還元</small></p><div class="kgx-ex"><b>1ポイント ＝ 1円</b><p class="kgx-sub">次回のお買い物からご利用可能</p></div><p class="kgx-sub">香典返しe-shopの会員様限定サービスです。</p></div>\n'
P += '<div class="kgx-mem"><p class="kgx-h">会員登録で、より便利にお買い物</p>\n<p>会員登録後、インターネットからご注文・ご決済いただくと、商品ご購入金額に応じてポイントが貯まります。</p>\n'
P += '<div class="kgx-g2" style="margin-top:14px">' + f'<div class="kgx-fe kgx-w">{I(COIN)}ポイントが貯まる<small>次回のお買い物に利用可能</small></div>' + f'<div class="kgx-fe kgx-w">{I(chr(60)+"rect x=\"5\" y=\"2\" width=\"16\" height=\"20\" rx=\"1\"/><path d=\"M2 6h5M2 12h5M2 18h5\"/><circle cx=\"13\" cy=\"8\" r=\"2.5\"/><path d=\"M8 17v-1a5 5 0 0 1 10 0v1\"/>")}住所入力の手間を削減<small>スムーズにご注文</small></div>' + '</div>\n'
P += f'<div class="kgx-btns"><a class="kgx-btn" href="{H}/_ga/login.cgi">新規会員登録　›</a><a class="kgx-btn" href="{H}/_ga/login.cgi">マイページ　›</a></div>\n</div>\n'
P += st('pointreturn1', '１．貯めたり使ったり！お得なポイント') + sec(
    f'<div class="kgx-pc"><b>ポイントを貯める</b><div>{I(CART)}<p class="kgx-eq"><span>100円 <small>税込</small></span><i>→</i><span class="kgx-gold">1pt</span></p><p class="kgx-sub">税込販売価格100円につき1ポイント付与</p></div></div>\n',
    f'<div class="kgx-pc"><b>ポイントを使う</b><div>{I(chr(60)+"rect x=\"2\" y=\"5\" width=\"20\" height=\"15\" rx=\"2\"/><path d=\"M2 7l16-5v3M22 10h-6a3 3 0 0 0 0 6h6M17 13h.1\"/>")}<p class="kgx-eq"><span class="kgx-gold">100pt</span><i>→</i><span>100円</span></p><p class="kgx-sub">次回のお買い物からご利用いただけます。</p></div></div>\n',
    '<div class="kgx-exs"><b>ポイント還元の一例</b>' + ''.join(f'<div><span>{a}円のお買い物</span><i>→</i><strong>{b} pt</strong></div>' for a, b in (('3,000', '30'), ('5,000', '50'), ('10,000', '100'), ('50,000', '500'), ('100,000', '1,000'))) + '<p class="kgx-sub">※税込販売価格を基準とした付与例です。</p></div>\n',
    '<p>ポイントは貯めてまとめてご利用いただくことも可能です。ポイント利用時は、ご購入金額から利用ポイント分を差し引いた金額に対して新たにポイントが付与されます。</p>\n')
P += st('pointreturn2', '２．保有ポイントの確認と有効期限') + sec(
    f'<p class="kgx-minor">{I(chr(60)+"circle cx=\"12\" cy=\"7\" r=\"4\"/><path d=\"M4 22v-2a8 8 0 0 1 16 0v2\"/>")}保有ポイントの確認</p>\n',
    '<p>マイページにログインし、「ポイント」から現在の保有ポイント数と有効期限をご確認いただけます。</p>\n<hr class="kgx-rule">\n',
    f'<p class="kgx-minor">{I(chr(60)+"rect x=\"3\" y=\"5\" width=\"18\" height=\"16\" rx=\"1\"/><path d=\"M7 2v6M17 2v6M3 10h18M7 14h2m3 0h2m3 0h1M7 17h2\"/>")}ポイントの有効期限</p>\n',
    '<div class="kgx-exp"><p>最終ご注文日から</p><p><b>24</b> <strong>カ月（2年間）</strong></p></div>\n',
    '<p>ポイントの使用・加算にかかわらず、最後にご注文いただいた日が有効期限の起点となります。</p>\n',
    '<p class="kgx-note">※2年間ご注文がない場合、保有ポイントは失効します。キャンペーン等により有効期限が延長される場合がございます。</p>\n')
P += st('pointreturn3', '３．ポイント加算のタイミング') + sec(
    f'<div class="kgx-flow"><div>{I(CART)}ご注文</div><i>›</i><div>{I(TRUCK)}商品出荷</div><i>›</i><div>{I(COIN, " style=\"stroke:#A1854E\"")}ポイント加算</div></div>\n',
    '<p>ポイントは、ご注文いただいた商品の出荷後に加算いたします。</p>\n')
P += st('pointreturn4', '４．ポイント付与に関するご注意・備考') + sec(
    '<div class="kgx-el"><b>✓　ポイント付与対象</b><div><strong>会員登録済みのお客様のインターネット注文</strong><p>クレジットカード・銀行振込・郵便振替・コンビニ決済</p></div><b>⊖　ポイント付与対象外</b><div><p>お電話・FAX・エクセル注文書からのご注文</p></div></div>\n',
    f'<div class="kgx-warm"><b>大口注文のお客様へ</b><p>お電話・FAX・エクセルでの大口注文のお客様には、<a href="{E(7)}">キャッシュバックキャンペーン</a>もご用意しております。</p></div>\n')

# ---------- 手提げ袋（entries/36） ----------
BAG = '<path d="M5 7h14l2 15H3L5 7zM8 9V5a4 4 0 0 1 8 0v4"/>'
T = f'<div class="kgx-offer">{I(BAG)}<h4>お手渡しする香典返しに</h4><p class="kgx-cap">ご購入の商品点数分まで</p><p class="kgx-big">手提げ袋<b>無料</b></p><hr><p class="kgx-sub">ご注文者様・送り主様のご自宅にお届けする商品が対象となります。</p></div>\n'
T += '<div class="kgx-g2">' + f'<div class="kgx-fe kgx-w">{I(chr(60)+"path d=\"M12 2 3 7v10l9 5 9-5V7zM3 7l9 5 9-5M12 12v10M7.5 4.5l9 5\"/>")}商品に合ったサイズ<small>商品の大きさに合わせてご用意</small></div>' + f'<div class="kgx-fe kgx-w">{I(BAG)}白無地の手提げ袋<small>弔事にふさわしいシンプルな紙袋</small></div>' + '</div>\n'
T += st('tesage1', '手提げ袋のご利用方法') + sec(steps([
    ('商品をご注文', 'ご希望の商品をカートに入れ、ご注文手続きへお進みください。'),
    ('必要枚数をご記入', 'ご注文時の通信欄または備考欄に、ご希望の枚数をご記入ください。'),
    ('商品と一緒にお届け', '商品に適したサイズの手提げ袋をご用意し、商品と一緒にお届けいたします。')], 'kgx-one', False),
    '<div class="kgx-eg"><b>通信欄・備考欄への記入例</b><div class="kgx-ev">手提げ袋10枚希望</div></div>\n')
T += st('tesage2', 'お届け方法による違い') + sec(
    '<div class="kgx-g2">' + f'<div class="kgx-dl"><b>ご自宅へのお届け</b><div>{I(chr(60)+"path d=\"m2 10 10-8 10 8M4 9v13h16V9M9 22V14h6v8\"/>")}<strong class="kgx-gold">無料</strong><p>ご購入点数分までご用意いたします。</p></div></div>' + f'<div class="kgx-dl"><b>先様への直接配送</b><div>{I(TRUCK)}<strong>原則<span class="kgs-nb">お付けしません</span></strong><p>必要な場合はご注文時にご指定ください。</p></div></div>' + '</div>\n',
    '<div class="kgx-note kgx-out"><b>個別配送で手提げ袋をご希望の場合</b>通信欄または備考欄に、以下のようにご記入ください。<div class="kgx-ev">二重包装・手提げ袋1枚希望</div></div>\n')
T += st('tesage3', '手提げ袋に関するご注意') + sec(
    '<div class="kgx-fee"><ul class="kgx-chk"><li>商品の大きさに合わせたサイズをご用意いたします。</li><li>手提げ袋の柄は白無地のみとなります。</li><li>先様への直接配送では、通常は手提げ袋をお付けしておりません。</li></ul>'
    '<b style="margin:12px 0 0;padding:12px 0 0;border-top:1px solid var(--x-line)">ご購入点数を超える追加分</b><div class="kgx-fr" style="margin:0;padding:4px 0 0;border:0"><span>手提げ袋1枚につき</span><b>110円 <small>税込</small></b></div></div>\n')

# ---------- 注文方法のカード（画像 60202296） ----------
MSVG = {'cart': CART, 'excel': '<rect x="3" y="2" width="18" height="20" rx="1"/><path d="M3 8h18M3 13h18M3 17h18M9 8v14M15 8v14"/>',
        'fax': '<path d="M6 9V3h12v6M6 17H3V9h18v8h-3M6 14h12v7H6zM17 12h1"/>', 'tel': '<path d="M7 3 4 3C1 3 2 8 4 12c3 6 8 10 15 10l2-4-5-3-3 3c-3-1-6-4-7-7l3-3z"/>'}
def methods():
    rows = (('cart', 'カートでご注文', 'サイトから簡単注文'), ('excel', 'Excelでご注文', '複数配送・大量注文に'), ('fax', 'FAXでご注文', '手書きで簡単注文'), ('tel', 'お電話でご注文', '専門スタッフが対応'))
    return '<div class="kgx-mg">\n' + ''.join(f'<div class="kgx-mc"><span class="kgx-mn">METHOD {i+1:02d}</span><svg viewBox="0 0 24 24" aria-hidden="true">{MSVG[k]}</svg><b>{t}</b><small>{s}</small><a href="{E(8)}#{k}" aria-label="{t}について詳しく見る">詳しく見る ↓</a></div>\n' for i, (k, t, s) in enumerate(rows)) + '</div>\n'

# ---------- 大口注文の特典（entries/233） ----------
def img(src, alt, href=None): return f'<a class="kgx-img" href="{href or src}"><img src="{src}" alt="{alt}"></a>\n' if href is not False else f'<div class="kgx-img"><img src="{src}" alt="{alt}"></div>\n'
def link(h, t): return f'<a class="kgx-link" href="{h}">{t}　›</a>\n'
K = toc([('cashback1', 'キャッシュバックキャンペーン'), ('cashback2', '完全自由文挨拶状の無料作成'), ('cashback3', '喪中はがきの無料サービス'), ('cashback4', '豊富な送料無料商品'), ('cashback5', '複数配送も簡単注文')])
K += '<div class="kgx-offer"><h4>大口注文のお客様限定特典</h4><p class="kgx-rate"><small>最大</small> 5%</p><p class="kgx-big">キャッシュバック</p><hr><div class="kgx-g2"><div class="kgx-fe kgx-bn">完全自由文挨拶状<b>無料</b></div><div class="kgx-fe kgx-bn">喪中はがき<b>無料</b></div></div><p class="kgx-sub">※無料作成サービスは商品代金10万円（税別）以上のご注文が対象です。</p></div>\n'
K += '<p>大口のご注文をいただくお客様へ、感謝の気持ちを込めて、さまざまな特典・サービスをご用意しております。複数配送や大量のご注文も、当店に安心してお任せください。</p>\n'
K += st('cashback1', '１．キャッシュバックキャンペーン') + sec(img(H + '/image/info/cashback.jpg', 'キャッシュバックキャンペーン', E(7)),
    '<div class="kgx-hl"><p>ご注文金額に応じて</p><p class="kgx-hb"><small>最大</small> 5% <small>還元</small></p></div>\n',
    '<p>ご注文合計金額に応じた、お得なキャッシュバックキャンペーンをご用意しております。</p>\n', link(E(7), 'キャンペーンの詳細はこちら'))
K += st('cashback2', '２．完全自由文挨拶状の無料作成') + sec(img(CARD, '完全自由文挨拶状', E(232)),
    '<div class="kgx-hl"><b>商品代金10万円（税別）以上</b><p class="kgx-reg">通常作成料金 3,300円</p><p class="kgx-hb">無料作成</p></div>\n',
    '<p>お世話になった方々へ、ご自身の言葉で感謝の気持ちをお伝えいただける、全文オリジナルの挨拶状をお作りいたします。</p>\n', link(E(232), '完全自由文挨拶状の詳細はこちら'))
K += st('cashback3', '３．喪中はがきの無料サービス') + sec(img(H + '/pic-labo/mochu1.gif', '喪中はがき', E(34)),
    '<div class="kgx-hl"><b>商品代金10万円以上</b><p class="kgx-sub">税別・送料除く</p><p class="kgx-hb">無料作成</p></div>\n',
    '<p>年賀のご挨拶を控える旨をお伝えする喪中はがきを無料で作成いたします。ご希望のお客様は、ご注文時にお申し付けください。</p>\n', link(E(34), '喪中はがきの詳細はこちら'))
K += st('cashback4', '４．豊富な送料無料商品') + sec(img(H + '/pic-labo/syohin260501.jpg', '送料無料商品', H + '/SHOP/9997/list.html'),
    '<div class="kgx-hl"><b>商品1点から</b><p class="kgx-hb">送料無料</p><p class="kgx-sub">※北海道・沖縄県は送料935円</p></div>\n',
    '<p>タオル・お茶・お菓子・食品・日用品など、送料無料の商品を豊富に取り揃えております。お届け先が多い場合にも、送料のご負担を抑えてご利用いただけます。</p>\n', link(H + '/SHOP/9997/list.html', '送料無料商品一覧はこちら'))
K += st('cashback5', '５．複数配送も簡単注文') + sec(img(H + '/image/excel/excelimage2.gif', 'エクセル注文書', E(224)),
    '<p>複数のお届け先への配送も、お客様のご利用環境に合わせた方法で簡単にご注文いただけます。</p>\n', methods(),
    '<div class="kgx-note"><b>お届け先が多いお客様にはエクセル注文がおすすめ</b>お手持ちの住所録をコピー＆ペーストすることで、一括でご注文いただけます。</div>\n', link(E(224), 'ご注文方法の詳細はこちら'))
HS = '<path d="M3 13V11a9 9 0 0 1 18 0v2M3 13h4v7H5a2 2 0 0 1-2-2zm18 0h-4v7h2a2 2 0 0 0 2-2zM17 20v1h-5"/>'
K += f'<div class="kgx-sup">{I(HS)}<b>ご注文からお届け完了まで<br>専門スタッフが丁寧にサポート</b><p>一件一件丁寧に対応し、最後のお届け先への配達完了まで確認いたします。</p><hr><p>大口注文・複数配送のご相談</p><a href="tel:0120994527">0120-994-527</a><p class="kgx-sub">受付時間：平日9:00〜17:00</p></div>\n'

if __name__ == '__main__':
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    build_b.BUILD = BUILD
    for x in (J, P, T, K):
        for tg in ('div', 'a', 'p', 'h3', 'b', 'svg', 'ul', 'li', 'figure', 'strong', 'small', 'span'):
            assert len(re.findall(r'<%s\b' % tg, x)) == len(re.findall(r'</%s>' % tg, x)), tg
    for n, o, sp in ((232, 'jiyubun4', J), (227, 'point4', P), (36, 'tesage4', T), (233, 'tokuten4', K)):
        body = wrap(f'e{n}.html', sp)
        page(f'e{n}.html', o + '.html', '"kg-sub","kg-free"', body, rd('kgs.css'), rd('kgs.js'))
        open(f'src/body_entries{n}.html', 'w', encoding='utf-8').write(body)
    # ご注文の流れ：選べるご注文方法の番号つきの一覧を、カードに差し替える
    import build_f
    old = re.search(r'<ol class="kgs-steps">\n<li><i class="kgs-n">１<s>．</s></i><b><a class="kgs-in".*?</ol>\n', build_f.N, re.S)
    assert old
    N = build_f.N.replace(old[0], methods())
    body = '<div class="free kgs kgs-order">\n<div class="kgs-pconly">\n' + orig('e2.html') + '\n</div>\n<div class="kgs-sponly" style="display:none">\n' + N + '</div>\n</div>\n'
    page('e2.html', 'nagare5.html', '"kg-sub","kg-free"', body, rd('kgs.css'), rd('kgs.js'))
    open('src/body_entries2.html', 'w', encoding='utf-8').write(body)
