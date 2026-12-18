# ご注文の流れ（entries/2）第3版：nagare3.html（先方の 2026-12-18 15:54・16:02 の指示）
#   ① 見出し（ページ名の帯）と目次の間を空ける（kgs.css：.kgs-sponly の先頭の目次に上の余白）
#   ② 選べるご注文方法は、先方の画像が届いていないので今の形のまま（再送待ち）
#   ③ ご注文からの流れを、先方の文章の4段階1つにまとめる（クレジットカード・銀行振込の2つの流れと注記はなくす）
#   ④ 「お届け先が多い場合」の欄と目次の行を削除
#   ⑤ 流れの下のサービス解説を、先方のデザイン案（60196574「ご注文の流れ　サービス解説.html」）の構成と文章に
#   PCは今の本文のまま（kgs-pconly）。
# 使い方：作業フォルダ（本番の生HTML e2.html と、src＝このフォルダ）で python3 src/build_f.py
import re, sys
sys.path.insert(0, 'src')
import build_b
from build_b import page
from build_c import orig, toc, h3, UP, E
BUILD = 'kgs-sample 2026-12-18 nagare3'

def tl(rows): return '<ol class="kgs-tl kgs-tl2">\n' + ''.join(f'<li><span class="kgs-tl-n">STEP<b>{i+1}</b></span><div><b>{t}</b><p>{x}</p></div></li>\n' for i, (t, x) in enumerate(rows)) + '</ol>\n'
SV = lambda d: f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
IC = [SV('<path d="M3 14v-3a9 9 0 1 1 18 0v3M3 13h2a2 2 0 0 1 2 2v3a1 1 0 0 1-1 1H5a2 2 0 0 1-2-2zm18 0h-2a2 2 0 0 0-2 2v3a1 1 0 0 0 1 1h1a2 2 0 0 0 2-2zM19 19c0 2-3 3-6 3"/>'),
      SV('<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8zM14 2v6h6M9 15l2 2 4-4"/>'),
      SV('<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M5 12v9h14v-9M12 8v13M12 8H8.5a2.5 2.5 0 1 1 2.1-4L12 8zm0 0h3.5a2.5 2.5 0 1 0-2.1-4L12 8z"/>'),
      SV('<path d="M2 5h13v12H2zM15 9h4l3 4v4h-7M2 17h3m4 0h8m4 0h1"/><circle cx="7" cy="18" r="2"/><circle cx="19" cy="18" r="2"/>'),
      SV('<path d="M12 3 3 8l9 5 9-5-9-5ZM3 8v8l9 5 3-1.7M12 13v8M21 8v4M7.5 5.5l9 5"/><path d="m16 17 2 2 4-4"/>')]
def card(i, t, ps, a=''): return (f'<a name="{a}"></a>\n' if a else '') + f'<div class="kgs-care"><div class="kgs-care-h"><span class="kgs-care-i">{IC[i]}</span><b>{t}</b></div>' + ''.join(f'<p>{x}</p>' for x in ps) + '</div>\n'

N = toc([('manner1', '納期について'), ('manner2', '選べるご注文方法'), ('manner4', 'ご注文からお届けまでの流れ')])
N += '<a name="nouki"></a>\n' + h3('manner1', '納期について')
N += '<table class="kgs-tb kgs-kv"><tbody><tr><th>発送</th><td>ご注文を受けて営業日の午前１１時までにご入金確認後、約３営業日後の発送となります。</td></tr><tr><th>営業日</th><td>祝日を除く月曜日から金曜日までをカウントいたします。</td></tr><tr><th>お届け</th><td>発送日の翌日もしくは翌々日が目安となります。</td></tr></tbody></table>\n'
N += '<p>それ以降の日にちをご指定の場合は、ご注文時にショッピングカート上でご記入ください。</p>\n<div class="kgs-note"><em>お急ぎの場合は、納期の短縮が可能な場合もございますので、まずはご連絡ください。</em></div>\n' + UP()
N += '<a name="houhou"></a>\n' + h3('manner2', '選べるご注文方法') + f'<p>当店では、<a href="{E(8)}">4種類のご注文方法</a>がございます。柔軟に対応しておりますので、お客様の環境やお好みに合わせてお選びください。</p>\n<p>いずれのご注文方法でも、銀行振込はもちろん、<b>クレジットカード決済にも対応</b>いたしております。</p>\n'
N += '<ol class="kgs-steps">\n' + ''.join(f'<li><i class="kgs-n">{n}<s>．</s></i><b><a class="kgs-in" href="{E(8)}#{a}">{t}</a></b><span>{x}</span></li>\n' for n, a, t, x in (('１', 'cart', '当サイトのカートを通してご注文', 'パソコンやスマホの操作に問題がない場合は、当サイトのカートを通してご注文いただくと便利です。'), ('２', 'excel', 'エクセルでのご注文', 'エクセルが使用可能で複数宛先への個別配送が必要な場合は、エクセルでのご注文が便利です。'), ('３', 'fax', 'FAXでのご注文', 'エクセルやネットでの操作が不安な場合は、FAXでのご注文も可能です。'), ('４', 'tel', 'お電話でのご注文', 'お届け先のメモがある場合は、お電話でのご注文もお受けいたしております。'))) + '</ol>\n' + UP()
N += '<a name="nagare"></a>\n' + h3('manner4', 'ご注文からお届けまでの流れ')
N += tl([('お支払い・ご注文確定（お客様）', 'コンビニ・銀行振込などをご選択のお客様はご注文確定後にお支払い方法のご案内をいたします。'),
         ('挨拶状の見本・発送予定日のご案内', 'ご入力内容やご希望のお届け日を確認し、当店から発送予定日のご案内をさせていただきます。'),
         ('商品の発送', 'メールにて商品発送のご案内をいたします。また追跡番号から配送状況をご確認いただけます。'),
         ('お届け完了', '全てのお届け先への配達完了を確認した後、当店からお届け完了のご連絡をいたします。')])
N += '<div class="kgs-carehero"><span>専門店ならではの心配り</span><b>ご注文からお届けまで<br>心を込めた丁寧な対応</b><p>大切な贈り物だからこそ、最後まで責任を持ってお手伝いいたします。</p></div>\n'
N += card(0, '専門スタッフによる丁寧な対応', ['ご注文をいただいた後、専門スタッフが在庫状況やのし・包装紙・挨拶状などを丁寧に確認し、ご注文内容をご案内いたします。'])
N += card(1, '安心の挨拶状事前確認', ['お名前入り挨拶状などは、事前に見本をメールにてお送りいたします。大切な方へお届けする挨拶状を、発送前にご確認いただけます。'])
N += card(2, '一品一品、心を込めたお仕立て', ['熟練のスタッフがのしや挨拶状を確認しながら、一品ずつ手作業で丁寧に包装・梱包いたします。'])
N += card(3, '発送後も安心の配送サポート', ['発送後はお荷物の追跡番号をメールにてご案内いたします。お客様ご自身でも配送状況をご確認いただけます。'], 'bangou')
N += f'<div class="kgs-care kgs-care-last"><div class="kgs-care-h"><span class="kgs-care-i">{IC[4]}</span><b>最後のお一人様まで<br>お届け完了をご報告</b></div><p>香典返しが無事に届いているか、ご心配になることもあるかと存じます。</p><p>当店では、すべてのお届け先への配達状況を確認し、最後のお一人様へのお届けが完了しましたら、お客様へご報告いたします。</p><p class="kgs-closing">お届けが完了するその時まで、責任を持って対応いたします。</p></div>\n' + UP()

if __name__ == '__main__':
    for x in ('div', 'ol', 'li', 'a', 'h3', 'p', 'span', 'b', 'i', 'table', 'tr', 'td', 'th', 'svg', 'em'):
        assert len(re.findall(r'<%s\b' % x, N)) == len(re.findall(r'</%s>' % x, N)), x
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    build_b.BUILD = BUILD
    body = '<div class="free kgs kgs-order">\n<div class="kgs-pconly">\n' + orig('e2.html') + '\n</div>\n<div class="kgs-sponly" style="display:none">\n' + N + '</div>\n</div>\n'
    page('e2.html', 'nagare3.html', '"kg-sub","kg-free"', body, rd('kgs.css'), rd('kgs.js'))
    open('src/body_entries2.html', 'w', encoding='utf-8').write(body)
