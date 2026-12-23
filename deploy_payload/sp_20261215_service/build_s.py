# 先方の 2026-12-24 03:34〜04:19 の指示を反映した見本（build_s.py）
#   oshiharai9（3）支給のデザイン案（60259213）の構成と文章で作り直し（スマホ用だけ。案の上の黒い「お支払い方法」の枠は金色の帯と重なるので使わない）
#   nagare11（2）Excel の印を支給の画像（60259224）に差し替え／tesage10（36）「個別配送で手提げ袋をご希望の場合」を記入例と同じ形に、チェックを紫に
#   cashback11（7）「お支払い方法別のご利用方法」の番号 01・02 を外す、支給の画像（60259287）をページ名のすぐ下に
# 使い方：python3 build_s.py 画像のフォルダ（画像を作り直すとき）。s_add.css はこの4ページだけに足す
import re, sys
from build_l import one, D, SP
BUILD = 'kgs-sample 2026-12-24 design-s'
IMG = 'https://koudengaeshi-sp.vercel.app/sp/img/'; H = 'https://koudengaesi-e-shop.net'
TOP = '<a class="kgu-tp" href="#kgs-top">ページトップへ</a>'
def im(f, alt, c='kgu-im'): return f'<div class="{c}"><img src="{IMG}{f}" alt="{alt}"></div>'
def bt(u, s): return f'<a class="kgu-bt" href="{u}">{s}</a>'
S = [('manner3', 'クレジットカード', im('pay-card.jpg', 'VISA、Mastercard、Diners Club、American Express、JCB') + '\n<p>VISA、Mastercard、Diners Club、American Express、JCBに対応しております。</p>\n<p class="kgu-nt">分割払い・リボ払いもご利用いただけます。</p>\n<h4>セキュリティ</h4>\n<p>カード番号の入力画面ではSSLによる暗号化通信を採用しています。当店にはお客様のカード情報を保存しておりません。</p>\n' + bt('https://cart.shopserve.jp/anshin/index.html', '詳しくはこちらから')),
     ('manner1', '銀行振込', '<h4>ご入金について</h4>\n<p>ご注文後にお送りするメールにて、振込先やお支払い金額をご確認ください。</p>\n<p class="kgu-nt">振込手数料はお客様のご負担となります。</p>\n<h4><a id="manner2" name="manner2"></a>銀行振込でお得なキャッシュバックキャンペーン</h4>\n' + im('pay-cashback.jpg', '最大5%。銀行振込・クレジット・郵振でお支払いのお客様限定 キャッシュバックキャンペーン', 'kgu-im kgu-bn') + '\n' + bt(H + '/hpgen/HPB/entries/7.html#cashback1', '詳しくはこちらから')),
     ('manner4', 'コンビニ払い', ''.join(f'<div class="kgu-md"><b>{b}</b>{im(f, a)}</div>\n' for b, f, a in (('コンビニ（番号端末式）', 'pay-cvs.jpg', 'ローソン、ファミリーマート、ミニストップ、デイリーヤマザキ'), ('銀行ATM', 'pay-atm.jpg', '三菱UFJ銀行、みずほ銀行、三井住友銀行、ちばぎん、りそな銀行、埼玉りそな銀行'), ('ネットバンキング他', 'pay-net.jpg', 'PayPay銀行、auじぶん銀行、ペイジー、住信SBIネット銀行、楽天銀行、WALLET'))) + '<p>ご注文完了画面や確認メールに表示されるお支払い番号をご利用ください。</p>\n<div class="kgu-wm kgu-dl">お支払い期限<br>ご注文日を含む<strong>6日以内</strong></div>\n<p>ご入金の確認後に発送手続きを進めます。</p>\n<div class="kgu-wm"><p>30万円以上のお支払いは、銀行ATMまたはネットバンキングをご利用ください。</p><p>セブンイレブンでのお支払いはご利用いただけません。</p></div>\n' + bt('https://cart6.shopserve.jp/shiharai/index.html', '手順はこちらから')),
     ('paypay', 'PayPay払い', im('pay-paypay.jpg', 'PayPay', 'kgu-im kgu-1') + '\n<p>いつもご利用のPayPayで簡単にお支払いいただけます。</p>'),
     ('amazonpay', 'Amazon Pay', im('pay-amazonpay.jpg', 'Amazon Pay', 'kgu-im kgu-1') + '\n<p>Amazonに登録済みの配送先や決済情報を使ってご注文いただけます。</p>\n<p>住所やカード情報を入力し直す必要がなく、スムーズにお買い物いただけます。</p>'),
     ('rakutenpay', '楽天Pay', im('pay-rakutenpay.jpg', '楽天Pay', 'kgu-im kgu-1') + '\n<p>楽天会員IDに登録された決済情報を使用できます。</p>\n<p>カード情報の再入力が不要で、楽天ポイントも利用できます。楽天カードでのお支払いでは楽天ポイントも貯まります。</p>'),
     ('manner5', 'エクセル・FAX・お電話でご注文の場合', '<p>当店でご注文内容を確認し、翌営業日までに、注文商品・合計金額・お支払い方法などをメールでお知らせいたします。</p>\n<p class="kgu-nt">ご注文後は当店からのご案内メールをお待ちください。</p>'),
     ('manner6', '領収書の発行について', '<p>お支払い方法に応じ、次の書類を領収書としてご利用いただけます。</p>\n<dl class="kgu-rc"><dt><b>銀行振込</b></dt><dd>金融機関の振込依頼書、払込受領書、入出金明細、取引明細など</dd><dt><b><span class="kgs-nb">クレジット</span><span class="kgs-nb">カード</span></b></dt><dd>カード会社が発行する利用明細</dd><dt><b><span class="kgs-nb">コンビニ・</span><span class="kgs-nb">ネットバンク・</span><span class="kgs-nb">電子マネー</span><span class="kgs-nb">決済</span></b></dt><dd>店頭や専用端末で受け取るレシート、領収書、取引明細など</dd></dl>\n<div class="kgu-wm"><b>当店発行の領収書をご希望の場合</b><p>ご注文フォームの通信欄または備考欄にご記入ください。PDFをメールでお送りいたします。</p><p>紙の領収書は発行しておりません。</p></div>')]
def pay(t):
    i = t.index('<div class="kgs-sponly"'); j = t.index('>', i) + 1; k = t.index('<div class="state_r">')
    tail = t[t.rindex('ページトップへ</a></div>', 0, k) + len('ページトップへ</a></div>'):]
    b = '\n<a id="kgs-top" name="kgs-top"></a>\n<nav class="kgu-toc"><b>お支払い方法の一覧</b><ul>\n' + ''.join(f'<li><a href="#{a}">{h}</a></li>\n' for a, h, _ in S) + '</ul></nav>\n'
    b += ''.join(f'<a id="{a}" name="{a}"></a>\n<div class="kgu-sec"><h3 class="title_c"><i>{n:02d}</i><span>{h}</span></h3>\n<div class="kgu-ct">\n{c}\n{TOP}\n</div></div>\n' for n, (a, h, c) in enumerate(S, 1))
    return t[:j] + b.rstrip('\n') + tail
def nagare(t):
    return one(t, 'img/icon-excel.png" width="64" height="64" alt="">', 'img/icon-excel2.png" width="64" height="64" alt="Excel">')
def tesage(t):
    t = one(t, '<div class="kgx-note kgx-out"><b>個別配送で手提げ袋をご希望の場合</b>通信欄または備考欄に、以下のようにご記入ください。<div class="kgx-ev">二重包装・手提げ袋1枚希望</div></div>',
            '<div class="kgx-eg kgu-eg"><b>個別配送で手提げ袋をご希望の場合</b><p>通信欄または備考欄に、以下のようにご記入ください。</p><div class="kgx-ev">二重包装・手提げ袋1枚希望</div></div>')
    return one(t, '<ul class="kgx-chk">', '<ul class="kgx-chk kgu-ck">')
def cash(t):
    for n, s in (('01', '銀行振込のお客様'), ('02', 'クレジットカードのお客様')): t = one(t, f'<b class="kgn-no"><i>{n}</i><span>{s}</span></b>', f'<b class="kgu-no">{s}</b>')
    a = '<div class="kgs-sponly kgx kgs-cb" style="display:none">\n'
    return one(t, a, a + f'<div class="kgm-hero"><img src="{IMG}cashback-kansha.jpg" width="1440" height="910" alt="当店からの感謝のお返し。大切な贈り物を、よりお得に、より上質に。当店をお選びいただいたお客様へ、心ばかりの感謝を込めた特別な還元サービス。ご購入金額やお支払い方法に応じて、キャッシュバック特典をご用意しております。"></div>\n')
JOBS = [('oshiharai8', 'oshiharai9', pay), ('nagare10', 'nagare11', nagare), ('tesage9', 'tesage10', tesage), ('cashback10', 'cashback11', cash)]
def images(d):
    from PIL import Image, ImageCms
    import io
    def srgb(f):
        i = Image.open(f); p = i.info.get('icc_profile'); i = i.convert('RGB')
        return ImageCms.profileToProfile(i, ImageCms.ImageCmsProfile(io.BytesIO(p)), ImageCms.createProfile('sRGB')) if p else i
    e = srgb(f'{d}/chitoseya_60259224.jpg').crop((93, 38, 693, 638)).point(lambda v: min(255, round(v * 255 / 243))).resize((256, 256), Image.LANCZOS); e.save(f'{SP}/img/icon-excel2.png')
    srgb(f'{d}/chitoseya_60259287.png').resize((1440, 910), Image.LANCZOS).save(f'{SP}/img/cashback-kansha.jpg', quality=88, optimize=True)
    c = Image.open(f'{SP}/img/cashback-table.jpg').convert('RGB'); c.crop((0, 0, 1440, 226)).save(f'{SP}/img/pay-cashback.jpg', quality=90)
if __name__ == '__main__':
    if len(sys.argv) > 1: images(sys.argv[1])
    rd = lambda p: open(p, encoding='utf-8').read(); Q = rd(f'{D}/s_add.css')
    for a, b, f in JOBS:
        t = rd(f'{SP}/{a}.html'); i = t.index('<div class="free'); j = t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i); t = t[:i] + f(t[i:j]) + t[j:]
        s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); assert e < t.index('<!-- kg-service end -->'); t = t[:e] + Q + t[e:]
        t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} {b} -->', t, count=1); assert k == 1, b
        open(f'{SP}/{b}.html', 'w', encoding='utf-8').write(t); print(b, end=' ')
