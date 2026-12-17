# 注文方法まわり3ページの見本（2026-12-18）
#   chumon.html  … entries/8  選べる4種のご注文方法（先方のイメージ 60189534「4種の注文方法案1.html」の構成と文章）
#   nagare.html  … entries/2  ご注文の流れ（文章は今のページのまま）
#   fukusu.html  … entries/224 複数配送・Excelでのご注文（文章は今のページのまま）
# PCは今の本文をそのまま残し（kgs-pconly）、スマホだけ新しい形を出す（kgs-sponly）。
# 同じアンカーが2つになるので、スマホでは kgs.js が PC側のアンカーを外す。PC版の契約のときに1つにまとめる。
import re, sys
from bs4 import BeautifulSoup, Comment
from build_b import page
BUILD = 'kgs-sample 2026-12-18 order1'
H = 'https://koudengaesi-e-shop.net'
E = lambda n: f'{H}/hpgen/HPB/entries/{n}.html'
XL, FX = f'{H}/file/order-Excel_kouden.xlsx', f'{H}/file/orderFAX-kouden.pdf'
MAIL = 'order@koudengaesi-e-shop.net'

def orig(src):
    """今の本文（journal-cont の中身）をそのまま返す。コメントも残す"""
    t = open(src, encoding='utf-8').read().replace('\r\n', '\n')
    s = t.index('<div class="journal-cont">') + len('<div class="journal-cont">'); e = t.index('<div class="state_r">')
    b = t[s:e].rstrip()
    assert b.endswith('</div>'); return b[:-6]
UP = lambda a='#', t='ページトップへ': f'<div class="kgs-up" align="right" style="margin-bottom: 10px;"><a href="{a}">{t}</a></div>\n'
def h3(i, t): return f'<a id="{i}" name="{i}"></a>\n<h3 class="m_choden">{t}</h3>\n'
def h4(t): return f'<h4 class="m_choden2">{t}</h4>\n'
def steps(xs): return '<ol class="kgs-steps">\n' + ''.join(f'<li><i class="kgs-n">{n}<s>．</s></i>{x}</li>\n' for n, x in zip('１２３４５６７８', xs)) + '</ol>\n'
def btn(h, t, c=''): return f'<a class="kgs-btn{c}" href="{h}">{t}</a>\n'
def contact(label, val): return f'<div class="kgs-contact"><span>{label}</span>{val}</div>\n'
def toc(rows): return '<div id="menuwrap">\n<div id="menumokuji">目次</div>\n<div id="menu_left">\n<ul>\n' + ''.join(f'<li class="kgs-l1 kgs-solo{" kgs-last" if i == len(rows) - 1 else ""}"><a href="#{a}"><span class="kgs-no" data-n="{i+1}">{i+1}．</span><span class="kgs-lb">{t}</span></a></li>\n' for i, (a, t) in enumerate(rows)) + '</ul>\n</div>\n<div style="clear: both;"></div>\n</div>\n'
TEL = '<div class="kgs-tel"><span class="kgs-en">ORDER &amp; SUPPORT</span><b>お電話でのご注文・ご相談</b><a href="tel:0120994527">0120-994-527</a><span>受付時間　平日 9:00〜17:00</span><span>ご相談のみでも、お気軽にお問い合わせください。</span></div>\n'
SVG = lambda d: f'<svg viewBox="0 0 32 32" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
IC = {'cart': SVG('<path d="M3 6h4l3 14h15l3-10H9"/><circle cx="12" cy="25.5" r="1.8"/><circle cx="23" cy="25.5" r="1.8"/>'),
      'excel': SVG('<rect x="6" y="5" width="20" height="22" rx="1"/><path d="M6 11.5h20M6 18h20M12.7 5v22M19.3 5v22"/>'),
      'fax': SVG('<path d="M9 12V5h14v7"/><rect x="5" y="12" width="22" height="10" rx="1"/><path d="M9 18h14v9H9z"/>'),
      'tel': SVG('<path d="M10.5 5.5 7 7.3c-1.4 1-1.6 3-.6 5.3 2.6 5.8 7.4 10.6 13.2 13.2 2.3 1 4.3.8 5.3-.6l1.8-3.5-5.2-3.3-2.6 2c-2.5-1.3-4.9-3.7-6.2-6.2l2-2.6z"/>')}

# ---------- 選べる4種のご注文方法（entries/8） ----------
def card(a, n, ic, t, s): return f'<a class="kgs-mt" href="#{a}"><span class="kgs-en">METHOD {n}</span>{IC[ic]}<b>{t}</b><small>{s}</small><span class="kgs-cta">詳しく見る</span></a>\n'
C = '<div class="kgs-hero"><span class="kgs-en">ORDER GUIDE</span><b>選べる4種のご注文方法</b><span>お客様に合わせた、便利なご注文方法。</span></div>\n'
C += '<a id="kgs-top" name="kgs-top"></a>\n<p>香典返しe-shopでは、カート・Excel・FAX・お電話の4つの方法でご注文を承ります。ご都合に合わせてお選びください。</p>\n'
C += '<div class="kgs-methods">\n' + card('cart', '01', 'cart', 'カートでご注文', 'サイトから簡単注文') + card('excel', '02', 'excel', 'Excelでご注文', '複数配送・大量注文に') + card('fax', '03', 'fax', 'FAXでご注文', '手書きで簡単注文') + card('tel', '04', 'tel', 'お電話でご注文', '専門スタッフが対応') + '</div>\n'
C += f'<div class="kgs-box"><b>複数配送・大量注文も安心</b><p>個別配送にも対応し、最後の一件までお届け状況を確認してご連絡します。</p><a href="{E(224)}">複数配送・大量注文について</a></div>\n'
C += '<p class="kgs-small">いずれの注文方法も、銀行振込・クレジットカード・コンビニ支払いに対応しています。</p>\n'
BACK = UP('#kgs-top', '注文方法一覧へ')
C += h3('cart', '１．当サイトよりご注文') + steps(['商品・のし・包装紙・挨拶状を選択', '商品をカートに入れる', 'ご購入者様情報を入力', 'お支払い方法・お届け先を指定', 'ご注文内容を確認して確定'])
C += '<div class="kgs-note">注文完了後、自動確認メールを送信します。決済完了当日から2営業日以内に発送予定日をメールでご案内します。クレジットカードは注文時に決済されます。のしや挨拶状、お届け希望日などの確認が必要な場合は別途ご連絡します。</div>\n' + btn(H + '/', '商品をお選びいただく') + BACK
C += h3('excel', '２．Excelでご注文') + f'<div class="kgs-panel"><b>複数のお届け先がある方に</b><p>商品番号の入力で商品名と価格を自動表示。のし・挨拶状もご指定いただけます。</p>' + btn(XL, 'Excel注文用紙をダウンロード', ' kgs-gr') + '</div>\n'
C += steps(['Excel注文用紙を保存', '「②お客様情報の入力」「③お届先情報の入力」に記入', '商品番号を入力して商品名・価格を確認', '記入済みファイルを保存し、メールに添付して送信']) + contact('Excel注文送信先', f'<a href="mailto:{MAIL}">{MAIL}</a>') + '<p class="kgs-small">通常、注文の営業日中または翌営業日に受注確認メールをお送りします。</p>\n' + BACK
C += h3('fax', '３．FAXでご注文') + '<div class="kgs-panel"><b>手書きで簡単注文</b><p>専用用紙に必要事項をご記入ください。</p>' + btn(FX, 'FAX注文用紙を開く（PDF）') + '</div>\n'
C += steps(['FAX注文用紙を開く', '印刷して必要事項を記入', '当店へFAXを送信']) + contact('FAX番号', '<b>050-3172-3040</b>') + '<p class="kgs-small">通常、注文当日から2営業日以内に受注確認メールをお送りします。PDFの閲覧には対応するソフトが必要です。</p>\n' + BACK
C += h3('tel', '４．お電話でご注文') + '<p>専門スタッフがご注文をお手伝いします。</p>\n<div class="kgs-contact kgs-left"><span>ご注文前にご確認いただきたいこと</span><ul class="kgs-check">' + ''.join(f'<li>{x}</li>' for x in ('商品番号', '商品名', '数量', '挨拶状', 'のし', '包装紙', 'お届け先住所・電話', 'お支払い方法')) + '</ul></div>\n'
C += '<p class="kgs-small">通常、注文当日から2営業日以内に受注確認メールをお送りします。複数配送にはExcel・FAX注文が便利です。お届け先一覧をメールやFAXでお送りいただくこともできます。</p>\n' + TEL + BACK

# ---------- ご注文の流れ（entries/2） ----------
def tl(rows): return '<ol class="kgs-tl">\n' + ''.join(f'<li><span class="kgs-tl-n">STEP<b>{i+1}</b></span><div>' + ''.join(f'<p>{x}</p>' for x in r) + '</div></li>\n' for i, r in enumerate(rows)) + '</ol>\n'
N = toc([('manner1', '納期について'), ('manner2', '選べるご注文方法'), ('manner3', 'お届け先が多い場合'), ('manner4', 'ご注文からお届けまでの流れ')])
N += '<a name="nouki"></a>\n' + h3('manner1', '納期について')
N += '<table class="kgs-tb kgs-kv"><tbody><tr><th>発送</th><td>ご注文を受けて営業日の午前１１時までにご入金確認後、約３営業日後の発送となります。</td></tr><tr><th>営業日</th><td>祝日を除く月曜日から金曜日までをカウントいたします。</td></tr><tr><th>お届け</th><td>発送日の翌日もしくは翌々日が目安となります。</td></tr></tbody></table>\n'
N += '<p>それ以降の日にちをご指定の場合は、ご注文時にショッピングカート上でご記入ください。</p>\n<div class="kgs-note"><em>お急ぎの場合は、納期の短縮が可能な場合もございますので、まずはご連絡ください。</em></div>\n' + UP()
N += '<a name="houhou"></a>\n' + h3('manner2', '選べるご注文方法') + f'<p>当店では、<a href="{E(8)}">4種類のご注文方法</a>がございます。柔軟に対応しておりますので、お客様の環境やお好みに合わせてお選びください。</p>\n<p>いずれのご注文方法でも、銀行振込はもちろん、<b>クレジットカード決済にも対応</b>いたしております。</p>\n'
N += '<ol class="kgs-steps">\n' + ''.join(f'<li><i class="kgs-n">{n}<s>．</s></i><b><a class="kgs-in" href="{E(8)}#{a}">{t}</a></b><span>{x}</span></li>\n' for n, a, t, x in (('１', 'cart', '当サイトのカートを通してご注文', 'パソコンやスマホの操作に問題がない場合は、当サイトのカートを通してご注文いただくと便利です。'), ('２', 'excel', 'エクセルでのご注文', 'エクセルが使用可能で複数宛先への個別配送が必要な場合は、エクセルでのご注文が便利です。'), ('３', 'fax', 'FAXでのご注文', 'エクセルやネットでの操作が不安な場合は、FAXでのご注文も可能です。'), ('４', 'tel', 'お電話でのご注文', 'お届け先のメモがある場合は、お電話でのご注文もお受けいたしております。'))) + '</ol>\n' + UP()
N += h3('manner3', 'お届け先が多い場合') + f'<div class="kgs-box"><p>お届け先が多い場合や大量のご注文もお任せください。簡単にご注文いただける方法がございます。</p><a href="{E(224)}">複数配送時のご注文方法をご確認ください</a></div>\n' + UP()
N += '<a name="nagare"></a>\n' + h3('manner4', 'ご注文からお届けまでの流れ')
N += h4('お支払いがクレジットカードの場合') + tl([['①ご注文・お支払い（お客様）', '②当店にてご注文内容の確認', '③発送予定日のご案内', '④挨拶状の見本'], ['①発送のご案内', '<small>送り状番号をお知らせいたします</small>'], ['①お届け完了報告', '<small>最後の１件までお届けを確認してからご報告いたします</small>']])
N += h4('お支払いが銀行振込、コンビニ端末式・銀行ATM・ネットバンクの場合') + tl([['①ご注文（お客様）', '②当店にてご注文内容の確認', '③お支払いのご案内'], ['①お支払い（お客様）', '②ご入金確認', '③発送予定日のご案内', '④挨拶状の見本'], ['①発送のご案内', '<small>送り状番号をお知らせいたします</small>'], ['①お届け完了報告', '<small>最後の１件までお届けを確認してからご報告いたします</small>']])
N += '<p class="kgs-small">※お支払い方法が銀行振り込み、コンビニ、銀行ATM、ネットバンクで名前入り挨拶状をご希望の場合、ご入金確認後に挨拶状の下書きファイルをメールにて送信いたします。</p>\n'
def feat(t, lead, ps): return '<div class="kgs-feat">' + h4(t) + f'<p class="kgs-lead2">{lead}</p>' + ''.join(f'<p>{x}</p>' for x in ps) + '</div>\n'
N += feat('ご注文の受付', '専門スタッフがお客様のご注文に対して、丁寧に対応させていただきます。', [f'ご注文を受けましたら、在庫状況、<a href="{E(29)}">のし、包装紙</a>、<a href="{E(31)}">挨拶状</a>などを確認後、ご注文内容に関する確認メールを送付させていただきます。'])
N += feat('挨拶状のお見本を作成、添付ファイルにてご確認いただけます', '先方にどのような挨拶状が届くのか気になりませんか？', ['ご指定の挨拶状について、下書き(JPG画像)をメールにて送付させていただきます。故人の続柄や俗名、差出人に間違いがないかご確認ください。', 'もし最終版をご覧になりたい場合は、お知らせいただければ、最終版をPDFファイルにてお送りいたします。'])
N += feat('専門スタッフによる商品発送準備', '丁寧な包装、梱包には自信があります。', ['専門のスタッフが1点1点丁寧に包装しています。のし・挨拶状・手提げ袋が間違いないか再確認しながらの作業となります。', '梱包時には荷崩れしないようエアパッキン等で保護してお送りしています。', '<small>※商品1点のみの場合は伝票直貼りとなりますのでご了承ください。</small>'])
N += '<a name="bangou"></a>\n' + feat('伝票番号をお知らせいたします', 'お客様ご自身でお荷物の配送状況がご確認いただけます。', ['お荷物の伝票番号をメールにてお送りしています。', 'ゆうパックか佐川急便のお荷物配送確認サービスシステムで、お客様ご自身もチェックできますので、受け取られたか否かのご確認ができます。', '<small>※カタログギフトなど一部の商品は、発送日の翌営業日以降のご連絡となる場合がございますので、あらかじめご了承の程、お願い申し上げます。</small>'])
N += feat('最後のお一人様まで受取完了報告をいたします', '最後の1人まで配達完了のお知らせをする当店だけの嬉しいサービス！', ['最後の1人がお受け取りになるまで当店でお調べしてお客様にお伝えします。', '本来、香典返しが宅配されたときには御礼の電話をしないのがマナーです。', 'しかし、本当に商品が届いているのか心配なものです。そんなときの安心サービスとして、お客様にご好評いただいております。', '<small>※配達完了のご報告は、全ての商品の到着完了から1～2週間後になる場合がございますので、あらかじめご了承の程、お願い申し上げます。</small>']) + UP()

# ---------- 複数配送（entries/224） ----------
F = toc([('hukusuuatesaki1', 'エクセルでご注文'), ('hukusuuatesaki2', 'お届け先一覧をメール等でご送付'), ('hukusuuatesaki3', '当サイトよりご注文'), ('hukusuuatesaki4', 'ファックスでご注文')])
F += '<p>香典返しe-shopでは、複数のお届け先への個別配送も簡単にご注文いただけます。</p>\n<p>複数のお届け先を簡単に入力できるエクセルファイルやショッピングカートのほか、メール、電話、FAXなど幅広いご注文方法をご用意しております。</p>\n<p>すべてのご注文方法で銀行振込、ゆうちょ振替はもちろん、<b>クレジットカード決済やコンビニ支払いにも対応</b>しております。ぜひ当店のサービスをご活用ください。</p>\n'
F += h3('hukusuuatesaki1', '１．エクセルでご注文') + f'<p>エクセルがご利用可能な場合は、<b>当店の<a href="{XL}">エクセル注文書</a>をご使用いただくと、複数のご住所やお名前を簡単に入力することができます</b>。</p>\n<ul class="kgs-list"><li><i class="kgs-m">◇</i>のしや挨拶状、包装紙なども併せてご指定いただけます。</li><li><i class="kgs-m">◇</i>エクセルなら商品番号を入力するだけで合計金額が自動計算されます。</li><li><i class="kgs-m">◇</i>既にエクセルに名前やご住所を作成されている場合は、コピー＆ペーストも可能です。</li></ul>\n'
F += '<p>エクセルファイルへの入力が完了しましたら<b>メールにファイルを添付して</b>お送りください。</p>\n' + contact('送信先', f'<a href="mailto:{MAIL}">{MAIL}</a>') + '<div class="kgs-panel">' + btn(XL, 'エクセル注文書をダウンロード', ' kgs-gr') + f'<a class="kgs-more" href="{E(139)}">エクセルでのご注文方法の詳細はこちら</a></div>\n' + UP()
F += h3('hukusuuatesaki2', '２．お届け先一覧をメール等でご送付') + '<p>お手元に<b>紙や画像でお届け先の一覧があり、贈りたい商品が決まっている場合は、メールやファックスなどでお送りください</b>。</p>\n<p>のしや挨拶状などその他の情報はメールやお電話でご連絡いただければ、ご注文をお受けすることが可能です。</p>\n<div class="kgs-note">以下の「４．ファックスでご注文」のFAX専用注文書を印刷いただいて手書きで記入し、画像に撮影して、その画像ファイルをメールでご送付いただいても結構です。</div>\n'
F += f'<div class="kgs-contact kgs-two"><span>メールアドレス</span><a href="mailto:{MAIL}">{MAIL}</a><span>FAX番号</span><b>050-3172-3040</b></div>\n<p><a class="kgs-in" href="{E(8)}#tel">お電話でのご注文方法の詳細はこちら</a></p>\n' + TEL.replace('<span class="kgs-en">ORDER &amp; SUPPORT</span><b>お電話でのご注文・ご相談</b>', '<b>お電話でのご注文</b>').replace('<span>ご相談のみでも、お気軽にお問い合わせください。</span>', '') + UP()
F += h3('hukusuuatesaki3', '３．当サイトよりご注文') + steps(['当サイトにてお好きな商品を<b>2個以上選んで、「カートに入れる」</b>を押して購入手続きを進めてください。', '次に、<b>「複数の住所へ送る（最大100か所まで）」</b>にチェックを入れてください。', 'それ以降の画面で、それぞれの宛先のご住所やお名前、のし、包装紙、挨拶状、差出人などを<b>１件ずつ追加しながら</b>ご入力いただけます。'])
F += '<div class="kgs-note">ご入力に時間がかかりそうな場合は、<em>マイページのアドレス帳に、複数のご住所やお名前などを入力しておくと永久に保存されます。</em>その後、カートでのご購入時にマイページのアドレス帳から宛先を選択していくと安心です。</div>\n' + f'<p><a class="kgs-in" href="{E(8)}#cart">当サイトからのご注文方法の詳細はこちら</a></p>\n' + UP()
F += h3('hukusuuatesaki4', '４．ファックスでご注文') + f'<p><b>エクセルの操作やインターネットでのご注文が難しい場合は、当店の<a href="{FX}">FAX専用注文書</a></b>を使いいただくことで、簡単にご注文が可能です。</p>\n'
F += steps(['FAX専用シートを印刷後、手書きで記入していきます。', '記入が終わりましたら、<b>050-3172-3040</b>に送信してください。']) + '<p>お届け先の住所やお名前の情報をメモ書きなどでお持ちの場合は、FAX専用注文書を使って、情報を整理しながら記入を進めていくと安心です。</p>\n<p>また、記入後の用紙を撮影してその画像ファイルを上記のメールアドレスにお送りいただいても結構です。</p>\n'
F += '<div class="kgs-panel">' + btn(FX, 'FAX専用注文書を開く（PDF）') + f'<a class="kgs-more" href="{E(8)}#fax">ファックスでのご注文方法の詳細はこちら</a></div>\n' + '<div class="kgs-box"><p><b>その他、ご不明点やご注文に不安がある場合は、お気軽にお電話ください。</b>専門スタッフが対応させていただきます。</p><p>香典返しe-shopでは一つずつ丁寧に包装を行った上で、最後の一個まで責任を持ってお届け状況を確認し、配送結果をご報告いたします。安心してご依頼ください。</p></div>\n' + UP()

PAGES = {8: ('chumon.html', C), 2: ('nagare.html', N), 224: ('fukusu.html', F)}
if __name__ == '__main__':
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    for n, (out, sp) in PAGES.items():
        for x in ('div', 'ol', 'ul', 'li', 'a', 'h3', 'h4', 'p', 'span', 'b', 'i', 'table', 'tr', 'td', 'th', 'small', 'em'):
            assert len(re.findall(r'<%s\b' % x, sp)) == len(re.findall(r'</%s>' % x, sp)), (out, x)
        body = '<div class="free kgs kgs-order">\n<div class="kgs-pconly">\n' + orig(f'e{n}.html') + '\n</div>\n<div class="kgs-sponly" style="display:none">\n' + sp + '</div>\n</div>\n'
        import build_b; build_b.BUILD = BUILD
        page(f'e{n}.html', out, '"kg-sub","kg-free"', body, rd('kgs.css'), rd('kgs.js'))
        open(f'src/body_entries{n}.html', 'w', encoding='utf-8').write(body)
