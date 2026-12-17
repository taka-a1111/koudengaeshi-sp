import re, sys
from urllib.parse import urljoin
HOST = 'https://koudengaesi-e-shop.net'
BUILD = 'kgs-sample 2026-12-18 v8'
UP = '<div class="kgs-up" align="right" style="margin-bottom: 10px;"><a href="#">ページトップへ</a></div>\n'

def fig(href, src, alt, title=None):
    return f'<a class="kgs-fig" href="{href}" target="_blank" title="{title or alt}"><img alt="{alt}" src="{src}"></a>\n'
def h3(i, t): return f'<a id="{i}" name="{i}"></a>\n<h3 class="m_choden">{t}</h3>\n'
def h4(i, t): return (f'<a id="{i}" name="{i}"></a>\n' if i else '') + f'<h4 class="m_choden2">{t}</h4>\n'
def sub(t): return f'<h4 class="tuiki2"><b>{t}</b></h4>\n'
def lst(items, cls=''): return f'<ul class="kgs-list{cls}">\n' + ''.join(f'<li><i class="kgs-m">◇</i>{x}</li>\n' for x in items) + '</ul>\n'
def note(t): return f'<div class="kgs-note"><i class="kgs-m">◇</i>{t}</div>\n'
def steps(items): return '<ol class="kgs-steps">\n' + ''.join(f'<li><i class="kgs-n">{n}<s>．</s></i>{x}</li>\n' for n, x in zip('１２３４５６', items)) + '</ol>\n'
def toc(rows):
    o, k = [], 0
    for i, (lv, a, t) in enumerate(rows):
        c = 'kgs-l1' if lv == 1 else 'kgs-l2' + (' kgs-r' if k % 2 else '')
        if lv == 2 and k % 2 == 0 and (i + 1 == len(rows) or rows[i+1][0] == 1): c += ' kgs-w'
        k = 0 if lv == 1 else k + 1
        if i == len(rows) - 1: c += ' kgs-last'
        if lv == 1:
            if i + 1 == len(rows) or rows[i+1][0] == 1: c += ' kgs-solo'
            m = re.match(r'([１-９])．(.*?)(（[^（）]*）)?$', t)
            t = f'<span class="kgs-no" data-n="{int(m[1])}">{m[1]}．</span><span class="kgs-lb">{m[2]}</span>' + (f'<span class="kgs-sm">{m[3]}</span>' if m[3] else '')
        o.append(f'<li class="{c}"><a href="#{a}">{t}</a></li>')
    return '<div id="menuwrap">\n<div id="menumokuji">目次</div>\n<div id="menu_left">\n<ul>\n' + '\n'.join(o) + '\n</ul>\n</div>\n<div style="clear: both;"></div>\n</div>\n'
def ask(x): return note(f'こちらの挨拶状をご希望の場合は、ご注文時の通信欄に<em>「{x}」</em>とご記載ください。')
def pick(x): return note(f'こちらの挨拶状をご希望の場合は、商品ページの挨拶状の欄で<em>「{x}」</em>をお選びください。')

P = '/pic-labo/'
def card(f, alt, title=None): return fig(P + f, P + f, alt, title)

# ---------------- 挨拶状 ----------------
# 1点ずつの形。並びは今のPCと同じ（名前・説明・画像）で、スマホだけ CSS で 画像・名前・説明・表 の順にする
def spec(use, rel, size): return '<table class="kgs-spec"><tbody>' + ''.join(f'<tr><th>{a}</th><td>{v}</td></tr>' for a, v in (('用途', use), ('宗教', rel), ('サイズ', size))) + '</tbody></table>\n'
def item(inner, use, size, rel='宗教を問わずお使いいただけます'): 
    return '<div class="kgs-item">\n' + inner + spec(use, rel, size) + '</div>\n'
def pc(t): return '\x00' + t   # PCだけに出す行（スマホでは表に入れる）
_l = lst
def lst(items, cls=''): return _l(items, cls).replace('<li><i class="kgs-m">◇</i>\x00', '<li class="kgs-pconly"><i class="kgs-m">◇</i>')
S_S = '<span>閉じた状態：縦12cm×横7.5cm</span><span>開いた状態：縦12cm×横15cm</span>'
S_L = '<span>閉じた状態：縦21cm×横10.5cm</span><span>開いた状態：縦21cm×横17cm</span>'
TBD = '<span class="kgs-tbd">（確認のうえ記載します）</span>'
MAIN = 'https://koudengaeshi-sp.vercel.app/sp/img/aisatsu-main-202612.jpg'   # 先方支給（2026-12-15）。本番では画像管理に入れて差し替える
A = f'<div class="kgs-main"><img alt="おもてなし ご挨拶状作成　感謝の気持ちを、上質な贈り物に込めて。厳選した挨拶状を一品一品、心を込めて手作業でお仕立てしております。お名前入り宗教に合わせたオーダーメイドの挨拶状を無料でご提供しております。" src="{MAIN}" width="1200" height="760"></div>\n'
A += toc([(1,'aisatsu1','１．香典返しの挨拶状について'),(1,'aisatsu13','２．カードタイプ定型文挨拶状'),
 (2,'aisatsu35','（１）定型文挨拶状（小）香典返し用'),(2,'aisatsu36','（２）定型文挨拶状（大）香典返し用'),(2,'aisatsu37','（３）定型文挨拶状（大）法事用'),
 (2,'aisatsu38','（４）香典返し・お礼が遅れた場合用'),(2,'aisatsu39','（５）法事・お礼が遅れた場合用'),(2,'aisatsu40','（６）香典返し・家族葬用'),(2,'aisatsu41','（７）法事・小規模用'),
 (1,'aisatsu16','３．カードタイプ宗教別・名前入り挨拶状'),(2,'aisatsu17','（１）仏教'),(2,'aisatsu30','（２）神道'),(2,'aisatsu31','（３）キリスト教'),(2,'aisatsu32','（４）天理教'),(2,'aisatsu33','（５）無宗教'),(2,'aisatsu34','（６）葬儀後の御礼'),
 (1,'aisatsu20','４．カタログギフト専用定型文挨拶状'),(1,'aisatsu3','５．奉書タイプ定型文挨拶状'),(1,'aisatsu23','６．挨拶状に関する備考（文章の修正、挨拶状の追加、自作の挨拶状など）')])
# 1章は先方の支給画像（2026-12-15 21:49）の構成。写真は奉書タイプの写真を仮に使う（スマホだけ）
A += '<div class="kgs-intro">\n' + h3('aisatsu1', '１．香典返しの挨拶状について') + '''<div class="kgs-lead"><b><span>品質にこだわり抜いた、</span><span>上質な挨拶状</span></b></div>
<p class="kgs-sub">一枚一枚、心を込めた手作業でお客様のご要望に合わせた挨拶状で、ワンランク上の仕上がりを演出します。</p>
<p>ご挨拶状とはお香典を頂いた方々に、感謝の気持ちや忌明けのご報告をお伝えする大変重要なものです。</p>
<p>そのため当店では挨拶状の品質や文面に特にこだわっております。</p>
<p>近年のネットショップでは挨拶状が指定できない、オーダーメイド作成は有料の店舗様が多くありますが、当店では様々なご用途に合わせた挨拶状17種類、宗教別・お名前入りの挨拶状も無料で承っております。</p>
<p>お世話になった方々へ感謝の思いをお伝えできるよう、専門スタッフが心を込めてお手伝いいたします。</p>
<div class="kgs-photo kgs-sponly" style="display:none"><img alt="" src="https://koudengaeshi-sp.vercel.app/sp/img/housho-photo.jpg" width="1159" height="609"></div>
</div>
''' + UP
A += '<a name="teikei"></a>\n' + h3('aisatsu13', '２．カードタイプ定型文挨拶状')
A += lst(['カードタイプ定型文挨拶状は、故人名や差出人様の記載がない一般的な挨拶状になります。','宗教を問わずお使いいただけます。<b>多くのお客様がご選択される挨拶状です。</b>'])
A += item(h4('aisatsu35','（１）定型文挨拶状（小）香典返し用') + lst(['葬儀・通夜に弔問に来られた方への香典返しの挨拶状です。',pc('閉じた状態で縦12cm×横7.5cm、開いた状態で縦12×横15cmの大きさとなります。')]) + fig('/image/aisatu/card01_1000.png','/image/aisatu/card01.png','カードタイプ香典返し挨拶状','カードタイプ見本'), '香典返し（葬儀・通夜に弔問に来られた方へ）', S_S)
A += item(h4('aisatsu36','（２）定型文挨拶状（大）香典返し用') + lst(['葬儀・通夜に弔問に来られた方、来られていない方への両方に使える香典返しの挨拶状です。',pc('閉じた状態で縦21cm×横10.5cm、開いた状態で縦21×横17cmの大きさとなります。')]) + card('card-koden-teikei_2020.jpg','香典返し用挨拶状'), '香典返し（弔問に来られた方・来られていない方の両方）', S_L)
A += item(h4('aisatsu37','（３）定型文挨拶状（大）法事用') + lst(['四十九日法要や一周忌法要などの法事の際に、お香典やお供え物、供花をいただいた方への挨拶状です。']) + card('card-hoji-teikei_2020.jpg','法事用挨拶状'), '法事（四十九日法要・一周忌法要など）', S_L)
A += item(h4('aisatsu38','（４）香典返し・お礼が遅れた場合用') + lst(['香典返しのお礼が遅れた場合の挨拶状です。']) + card('card-koden-teikei_oreigaokureta.jpg','香典返し・お礼が遅れた場合'), '香典返し（お礼が遅れた場合）', TBD)
A += item(h4('aisatsu39','（５）法事・お礼が遅れた場合用') + lst(['法事の際にお香典やお供え物、供花などをいただいた方へのお礼が遅れた場合の挨拶状です。']) + card('card-koden-teikei_oreigaokureta_houji.jpg','法事用・お礼が遅れた場合','法事・お礼が遅れた場合'), '法事（お礼が遅れた場合）', TBD)
A += item(h4('aisatsu40','（６）香典返し・家族葬用') + lst(['何らかの理由で葬儀・通夜を家族葬や近親者のみで小規模にて行った場合の香典返しの挨拶状です。']) + card('card-koden-teikei_kinsinsyanomi.jpg','香典返し家族葬用','香典返し・家族葬用'), '香典返し（家族葬・近親者のみの葬儀）', TBD)
A += item(h4('aisatsu41','（７）法事・小規模用') + lst(['何らかの理由で法事を近親者のみで小規模で行った場合の挨拶状です。']) + card('card-koden-teikei_kinsinsyanomi_houji.jpg','法事・小規模用'), '法事（近親者のみの小規模な法事）', TBD) + UP
A += h3('aisatsu16','３．カードタイプ宗教別・名前入り挨拶状')
A += lst(['カードタイプ宗教別・名前入り挨拶状は、<b>四十九日の別名や一周忌などの法要名、宗教ごとに選択でき、故人名や差出人様名、年月を記入できます</b>。','以下の赤枠の部分が変更可能な箇所となります。宗教別に文面に違いがございます。','<b>仏教は戒名、神道は諡（おくりな）、キリスト教は洗礼名（クリスチャンネーム）などを追記できます</b>。ご希望の場合はご注文時にご連絡ください。','閉じた状態で縦21cm×横10.5cm、開いた状態で縦21×横17cmの大きさとなります。'])
A += h4('aisatsu17','（１）仏教') + '<div class="kgs-grid">\n' + ''.join('<div>' + sub('▼ ' + t) + card(f, t + '用挨拶状') + '</div>\n' for t, f in [('四十九日','card-sijyu_2020.jpg'),('満中陰志','card-manchu_2020.jpg'),('忌明志','card-kiake_2020.jpg'),('七七日忌','card-77_2020.jpg')]) + '</div>\n'
A += sub('▼ 一周忌') + lst(['以下の挨拶状は、「一周忌」の法要名の部分を「三回忌」「七回忌」「十三回忌」「十七回忌」のように変更することが可能です。法要名の変更をご希望の場合は、ご注文時の通信欄にその旨をご記載ください。']) + card('card-issyuki_2020.jpg','一周忌用挨拶状')
A += '<div class="kgs-grid" style="margin-top:30px">\n' + ''.join('<div>' + h4(i, t) + card(f, a + '用挨拶状') + '</div>\n' for i, t, a, f in [('aisatsu30','（２）神道','神道','card-sindo_2020.jpg'),('aisatsu31','（３）キリスト教','キリスト教','card-kirisuto_2020.jpg'),('aisatsu32','（４）天理教','天理教','card-tenri_2020.jpg'),('aisatsu33','（５）無宗教','無宗教','card-mu_2020.jpg')]) + '</div>\n'
A += h4('aisatsu34','（６）葬儀後の御礼') + card('card-sogigo_2020.jpg','葬儀後の御礼用挨拶状') + UP
A += h3('aisatsu20','４．カタログギフト専用定型文挨拶状')
A += lst(['カタログギフトには、カタログギフト専用の文言を入れたカードタイプ挨拶状として、香典返し用と法要・法事用の2種類の挨拶状をご用意しております。'])
A += item('<a id="aisatsu21" name="aisatsu21"></a>\n' + sub('<span class="kgs-pconly">▼</span>香典返し用（ご霊前のお礼）') + lst(['葬儀・通夜に弔問に来られた方と来られていない方への両方に使える香典返しの挨拶状です。']) + fig('/image/aisatu/card-2reizen.jpg','/image/aisatu/card-2reizen.jpg','香典返し用挨拶状（ご霊前のお礼）','香典返し用（ご霊前のお礼）').replace('class="kgs-fig"','class="kgs-fig kgs-tall"'), '香典返し（ご霊前のお礼）', '縦21cm×横17cm')
A += item('<a id="aisatsu22" name="aisatsu22"></a>\n' + sub('<span class="kgs-pconly">▼ </span>法要・法事用') + lst(['法要・法事に参列された方と参列されていない方の両方に使える挨拶状です。']) + fig('/image/aisatu/card-3houyou.jpg','/image/aisatu/card-3houyou.jpg','法要・法事用挨拶状','法要・法事用').replace('class="kgs-fig"','class="kgs-fig kgs-tall"'), '法要・法事', '縦21cm×横17cm') + UP
# 奉書：支給写真（60161112）と文の見本を1か所でスライド（先方の指示 2026-12-16 00:54）
HP = 'https://koudengaeshi-sp.vercel.app/sp/img/housho-photo.jpg'
A += h3('aisatsu3','５．奉書タイプ定型文挨拶状') + '<a id="aisatsu4" name="aisatsu4"></a>\n<div class="kgs-item">\n<a id="aisatsu6" name="aisatsu6"></a>\n<div class="kgs-slide"><div class="kgs-track">\n' + fig(HP, HP, '香典返し　奉書タイプ挨拶状') + fig('/image/aisatu/teikei_houji.gif','/image/aisatu/teikei_houji.gif','法事用挨拶状') + '</div></div>\n'
A += sub('<span class="kgs-pconly">▼ </span>法事用挨拶状') + lst([pc('和紙調の奉書に印刷し、封筒にお入れいたします。')]) + spec('法事','宗教を問わずお使いいただけます','和紙調の奉書に印刷し、封筒にお入れいたします。').replace('サイズ','仕様') + ask('奉書タイプ・法事用') + '</div>\n<a name="original"></a>\n<a id="aisatsu7" name="aisatsu7"></a>\n' + UP
A += '<div class="kgs-acc">\n' + h3('aisatsu23','<i class="kgs-no" data-n="6">６．</i><span class="kgs-ht">挨拶状に関する備考<small>（オリジナル文、挨拶状の追加、自作の挨拶状など）</small></span>') + '<div class="kgs-accb">\n'
A += lst(['カードタイプの挨拶状は<b>行数の変更を伴わない修正前後各5文字以内の修正は無料で対応可能</b>です。ご注文時にご希望内容をご相談ください。','カードタイプの挨拶状（大）は、ご希望に応じて文章を修正したり、全文をオリジナルの内容で作成することができます。その場合は、完全自由文として有料（３，３００円・税込）にて承ります。商品個数を超える追加分の挨拶状は１枚２２０円（税込）にて承ります。挨拶状の料金はカート上に表示されませんので、後ほどメールにてご連絡いたします。','挨拶状は商品１個につき１枚まで無料で、追加分の挨拶状は１枚２２０円（税込）にて承ります。','挨拶状の追加枚数は、商品個数の２分の１までとさせていただきます。(例：商品点数が１０個の場合、追加分の挨拶状は５枚まで）','挨拶状の送料はお届け先にご注文の商品と同梱できる場合は無料です。挨拶状のみを配送する場合は送料及び事務手数料として1件あたり７１５円（北海道・沖縄県１，６５０円）をご負担いただきます。','ご自身で作成した自作の挨拶状やメッセージカード等の同梱も無料にて承ります。同梱方法につきましては後ほどメールにてご連絡いたします。'], ' kgs-rule') + '</div>\n</div>\n' + UP

# ---------------- のし・包装紙 ----------------
E31, E36 = HOST + '/hpgen/HPB/entries/31.html', HOST + '/hpgen/HPB/entries/36.html'
IMG = 'https://koudengaeshi-sp.vercel.app/sp/img/'   # 見本用の切り出し画像。本番では画像管理に入れて差し替える
SITA = '喪主様の姓（例：鈴木、鈴木家など）'
def nosi(src, alt, cells):
    """PCは今の見た目（1枚の画像と文）、スマホは 枠つき画像・名前・説明・表（先方の見本画像の形）"""
    o = '<div class="kgs-nosi">\n'
    for (t, main, om, img, ue, rel, use), side in zip(cells, ('kgs-hl', 'kgs-hr')):
        o += f'<div class="{side} kgs-item"><a class="kgs-pconly" href="{src}" target="_blank" title="{alt}"><img alt="{t}" src="{src}"></a>\n'
        o += f'<a class="kgs-fig kgs-paper kgs-sponly" style="display:none" href="{IMG}{img}" target="_blank" title="{t}"><img alt="{t}" src="{IMG}{img}" width="1020" height="731"></a>\n'
        o += h4('', t) + f'<div class="kgs-tx">{main}' + (f'<span class="kgs-om">【表書き】　{om}</span>' if om else '') + '</div>\n'
        o += '<table class="kgs-spec"><tbody>' + ''.join(f'<tr><th>{x}</th><td>{y}</td></tr>' for x, y in (('のし上', ue), ('宗教', rel), ('用途', use))) + '</tbody></table></div>\n'
    return o + '</div>\n'
WB = '/image/tokuten/p_backB_2023.jpg'
NMAIN = IMG + 'noshi-main-202612.jpg'   # 先方支給（2026-12-16 13:06、60166067）
N = f'<div class="kgs-main"><img alt="匠の仕事 のし・包装紙　大切な贈り物だからこそ、細部にまでこだわりを。第一印象を決める包装紙と、格式を重んじたのし紙。日本の贈答文化を大切にしながら、熟練のスタッフが一品ずつ手作業でお包みし、大切な方への感謝の想いを、品格ある装いでお届けいたします。" src="{NMAIN}" width="1158" height="730"></div>\n'
N += toc([(1,'nosi1','１．香典返しののし・包装紙について'),(1,'nosi2','２．かけ紙（のし）の種類について'),(1,'nosi3','３．かけ紙（のし）の表書きについて'),(1,'nosi4','４．包装紙について'),(1,'nosi5','５．ご利用方法'),(1,'nosi6','６．のし・包装紙に関する備考')])
# 1章の文章は先方の支給（2026-12-16 13:06）
N += '<div class="kgs-intro">\n' + h3('nosi1','１．香典返しののし・包装紙について') + '''<div class="kgs-lead"><b><span>専門店だからできる</span><span>最上級の品質</span></b></div>
<p class="kgs-sub">当店では、のし・包装紙を無料でご提供しております。</p>
<p>四十九日や年忌法要など、様々な用途でお使いいただけるものから、宗教問わずお使いいただけるもの、神道用・キリスト教用など<span class="kgs-nb">幅広くご用意しております。</span></p>
<p>一般的なネットショップでは、のし上・のし下の文字指定ができない店舗様も多くございますが、当店ではご希望の表書きやお名前をお入れするなど、柔軟に対応しております。</p>
<p>ご不明な点やご要望がございましたら、お気軽にご相談ください。専門スタッフが丁寧に対応いたします。</p>
</div>
'''
N += UP + h3('nosi2','２．かけ紙（のし）の種類について')
B1 = '仏教の通夜～葬儀告別式～法要の時に喪家に贈る弔慰品や喪家からのお香典返しの品に用いられます。'
B2 = '通夜～葬儀告別式～法要の時に喪家に贈る弔慰品や喪家からのお香典返しの品に用いられます。'
# 説明文と表は先方の支給（2026-12-17 23:26）
USE = 'お香典返し・法事の返礼品・お供え物'
N += nosi(P + 'nosi-A.gif','蓮入り結び切り・蓮なし結び切り',[('蓮入り結び切り','<span>仏教の弔事全般に用いられ、お香典返しや法要の返礼品などに幅広くご使用いただけます。</span>','志、忌明志、満中陰志、粗供養、御供など','noshi-hasu-202612.jpg','志、忌明志、満中陰志、粗供養、御供など','仏教',USE),('蓮なし結び切り','<span>宗教を問わずご使用いただける、一般的な弔事用の掛け紙です。</span>','志、忌明志、満中陰志、偲び草、御供など','noshi-hasunashi-202612.jpg','志、忌明志、満中陰志、偲び草、御供など','宗教問わず使用可能',USE)])
N += nosi(P + 'nosi-B.gif','黄白・デザインかけ紙',[('黄白','<span>主に関西地方を中心とした西日本で用いられる掛け紙で、宗教を問わずご使用いただけます。</span>','志、偲び草、満中陰志、召天記念など','noshi-kishiro-202612.jpg','志、偲び草、満中陰志、召天記念など','宗教問わず使用可能',USE),('デザイン掛け紙','<span>故人を偲ぶ気持ちや感謝の想いを、柔らかく上品にお伝えできる掛け紙です。</span>','志、偲び草、御供など','noshi-design-202612.jpg','志、偲び草、御供など','宗教問わず使用可能',USE)])
N += UP + h3('nosi3','<span class="kgs-nb">３．かけ紙（のし）の</span>表書きについて') + '''<p>のしの表書きは宗教により違いがありますが、どの宗教にも使用可能で一般的な「志」が多く用いられます。</p>
<p class="kgs-pconly">仏式では「忌明志」「満中陰志」「粗供養」などとも書きます。</p>
<p class="kgs-pconly">神式、キリスト教では「偲び草」あるいは「召天記念」などと記します。水引の下には喪家の苗字を書きます。</p>
''' + fig('/image/tokuten/omotegaki.gif','/image/tokuten/omotegaki.gif','かけ紙表書き').replace('class="kgs-fig"','class="kgs-pconly"') + '<div class="kgs-item kgs-sponly" style="display:none;margin-bottom:8px"><a class="kgs-fig kgs-paper" href="' + IMG + 'noshi-omotegaki-202612.jpg" target="_blank" title="かけ紙表書き"><img alt="かけ紙表書き。のし上に志、のし下に山田と入れた例" src="' + IMG + 'noshi-omotegaki-202612.jpg" width="1116" height="730"></a></div>\n'
def tb(t, rows): return f'<h4 class="kgs-tbh">{t}</h4>\n<table class="kgs-tb"><tbody>\n' + ''.join(f'<tr><th>{a}</th><td>{b}</td></tr>\n' for a, b in rows) + '</tbody></table>\n'
N += '<div class="kgs-sum kgs-sponly" style="display:none">\n'
N += tb('のしの種類と水引', [('蓮入り<small>（藍銀）</small>','仏教の弔事全般に用いられます。'),('蓮なし<small>（黒白）</small>','宗教を問わずご使用いただけます。'),('黄白<small>（黄銀）</small>','主に関西地方を中心とした西日本で、宗教を問わずご使用いただけます。'),('デザイン<small>（水引なし）</small>','宗教を問わずご使用いただけます。')])
N += tb('表書き（のし上）', [('志<small>（こころざし）</small>','宗教を問わず使用される最も一般的な表書きです。'),('忌明志<small>（きめいし）</small>','仏式の三十五日や四十九日など、忌明けの際の返礼品に使用されます。'),('満中陰志<small>（まんちゅういんし）</small>','主に関西地方で、四十九日の忌明けの返礼品に使用されます。'),('粗供養<small>（そくよう）</small>','主に西日本で、法要の参列者への返礼品などに使用されます。'),('偲び草<small>（しのびぐさ）</small>召天記念<small>（しょうてんきねん）</small>','主に神道やキリスト教に使用されます。'),('御供<small>（おそなえ）</small>','葬儀や法要などの際に、故人へのお供え物を贈る場合に使用されます。'),('その他の表書き','初盆・新盆・<i style="white-space:nowrap">茶の子</i>・一周忌・三回忌・五十日祭など、上記以外の表書きもご指定いただけます。')])
N += tb('表書き（のし下）', [('お名前','<span>水引の下に、喪主様の姓（喪家の苗字）を記入します。</span><span>例）鈴木、鈴木家など</span>'),('ご記名の形','基本は〇〇（苗字のみ）としますが、〇〇家（苗字＋家）や無記名もご指定できます。')])
N += tb('文字の色・字体', [('文字の色','基本は薄墨でご用意いたしますが、黒の場合はご指定ください。'),('旧字体など','<span>ご指定いただければ、変換できない漢字や旧字体も対応可能です。</span><span>例）はしごだか、たつざき、はま（旧字体）、芳（芳の草冠の真ん中が離れている旧字）など</span>')])
N += '<p>表書きは地域によっても異なりますので、上記を参考にした上でご指定ください。</p>\n</div>\n'
N += lst(['表書きは上記以外にもご指定いただけます。<br>(例：粗供養・初盆・新盆・茶の子・一周忌・〇〇回忌など)','文字色は基本＝薄墨でご用意致しますが、黒の場合はご指定ください。','ご記名は基本＝〇〇(苗字のみ)としますが、○○家(苗字＋家)や無記名もご指定できます。','ご指定いただければ以下のような変換できない漢字や旧字体も対応可能です。<br>（例：はしごだか、たつざき、はま（旧字体）、芳（芳の草冠の真ん中が離れている旧字）など）','表書きは地域によっても異なりますので、上記を参考にした上でご指定ください。'], ' kgs-rule kgs-pconly')
N += UP + '<a name="paper"></a>\n' + h3('nosi4','４．包装紙について') + '<p>包装紙は、以下の中からすべて無料でお選びいただけます。</p>\n<div class="kgs-note"><em>★「A：菊小紋」は当店推奨品です！</em>香典返しに相応しい上品で良質な包装紙です。</div>\n' + '<div class="kgs-pconly">\n' + card('a.jpg','包装紙A 菊小紋') + fig('/image/tokuten/p_backB_2023.jpg','/image/tokuten/p_backB_2023.jpg','包装紙一覧') + '</div>\n'
N += '<div class="kgs-wrap kgs-sponly" style="display:none">\n' + ''.join(f'<div{" class=" + chr(34) + "kgs-wide" + chr(34) if k == "A" else ""}><a href="{h}" target="_blank" title="包装紙{k} {t}"><img alt="包装紙{k} {t}" src="{IMG}wrap-{k.lower()}.jpg"></a><p><i>{k}</i>{t}</p></div>\n' for k, t, h in (('A','菊小紋',P+'a.jpg'),('B','和紙調シンプル',WB),('C','菊凪',WB),('D','華小紋',WB),('E','かすみ桜',WB))) + '</div>\n'
N += UP + h3('nosi5','５．ご利用方法') + h4('','掛け紙(のし)・包装紙のご指定方法') + '<p>のしと包装紙は、商品ページにそれぞれ選択項目がございますので、以下のように進めてください。</p>\n' + steps(['のし紙の種類をプルダウンから選択（黒白、蓮入り藍銀、黄白、デザイン掛け紙）','表書きののし上を選択（志、満中陰志、偲び草など）','のし下のお名前（喪主様、喪家の苗字）をご記入ください','包装紙をプルダウンから選択','挨拶状をプルダウンから選択']) + '<p>選択項目以外の表書きの場合は備考欄にご記入ください。<br>名前入り挨拶状の詳細や手提げ袋のご指定は、カート内の通信欄でご連絡ください。</p>\n'
AR = '<span class="kgs-ar">⇒</span>'
flow = lambda xs: ''.join('<span class="kgs-g">' + (AR if i else '') + f'<span class="kgs-st">{x}</span></span>' for i, x in enumerate(xs))
N += UP + '<div class="kgs-acc">\n' + h3('nosi6','<i class="kgs-no" data-n="6">６．</i><span class="kgs-ht">のし・包装紙に関する備考</span>') + '<div class="kgs-accb">\n' + h4('','包装の形態について') + lst(['<b>通常、のしは内のし（包装紙の内側に貼付）にて対応いたしております。</b>外のし（包装紙の外側に貼付）をご希望の場合は、ご注文時にショッピングカートの通信欄にその旨を記入ください。但し、外のしはご注文者様以外への個別宅配の場合は、お受けいたしておりませんので、ご了承ください。','包装は、商品の化粧箱の上に、封筒に入った挨拶状をずれないように小さなテープで固定し、その上にのしをかけて、さらに包装紙でお包みいたします。'])
N += h4('','お届け時の包装形態について') + lst(['お届け時の包装形態は、1個のみの場合と複数個の場合で以下のように異なります。']) + '<div class="kgs-flow"><b>・1個の配送の場合</b><br>' + flow(['商品の化粧箱','挨拶状','のし','包装紙','宛名ラベルを貼付']) + '</div>\n<div class="kgs-flow"><b>・2個以上の配送の場合</b><br>' + flow(['商品の化粧箱','挨拶状','のし','包装紙','商品をダンボールに収納（商品の間や周りにエアキャップまたは紙を緩衝材として挿入）','ダンボールに宛名ラベルを貼付']) + '</div>\n'
N += lst(['1個の配送で手渡しするようなケースは、宛名ラベルが包装紙に貼付されていると不都合となります。その場合は、厚手の紙袋による二重包装も可能ですので、通信欄にその旨をご記載ください。',f'<a class="kgs-in" href="{E36}">手提げ袋</a>が必要な場合は、ご購入の商品点数分までを無料でご提供いたしますので、必要枚数をカート上でご指定ください。'])
N += h4('','のし・包装紙の追加について') + lst(['のしと包装紙は商品にお付けする分は無料ですが、追加分はのしと包装紙の１セットで３３０円（税込）となります。']) + '<p><b>当店では、先様に良い印象を持ってもらえるよう、特に包装には気をつかい丁寧に行っております。どうぞ安心してご依頼ください。</b></p>\n</div>\n</div>\n' + UP

BODY = {31: A, 29: N}
for n in BODY: BODY[n] = '<div class="free kgs">\n' + BODY[n] + '</div>\n'

if __name__ == '__main__':
    css, js = open('src/kgs.css').read(), open('src/kgs.js').read()
    out = {29: 'noshi5.html'}   # 挨拶状を作り直すときは 31: 'aisatsu7.html' のように番号を増やして足す
    for n, f in out.items():
        assert all(len(re.findall(r'<%s\b' % t, BODY[n])) == len(re.findall(r'</%s>' % t, BODY[n])) for t in ('div','ul','ol','li','a','h3','h4','p','span','table','tr','td','th','b','i')), f
        t = open(f'e{n}.html', encoding='utf-8').read().replace('\r\n', '\n')
        # 計測・外部レコメンドのスクリプトを外す
        bad = re.compile(r'gtag|TRACKING/tracking\.php|googletagmanager|google-analytics|_gaq|ytag|yjDataLayer|s\.yimg\.jp|ec-optimizer|ExpSc|ExpSid|estore_beacon|esShopKey|ie7-js', re.I)
        cnt = [0]
        def rm(m):
            if bad.search(m[0]): cnt[0] += 1; return ''
            return m[0]
        t = re.sub(r'<script\b[^>]*>.*?</script>', rm, t, flags=re.S | re.I)
        t = re.sub(r'<noscript\b[^>]*>.*?</noscript>', rm, t, flags=re.S)
        s = t.index('<div class="journal-cont">') + len('<div class="journal-cont">')
        e = t.index('<div class="state_r">')
        t = t[:s] + '\n' + BODY[n] + '</div>\n\n    ' + t[e:]
        t = re.sub(r'(\b(?:src|href|action|data-src|poster)\s*=\s*["\'])\s*(/(?!/)[^"\']*)', lambda m: m[1] + HOST + m[2], t)
        t = re.sub(r'url\((["\']?)(/(?!/)[^)"\']*)', lambda m: f'url({m[1]}{HOST}{m[2]}', t)
        # 見本どうしを行き来できるようにする
        s = t.index('<div class="free kgs">'); e = t.index('<div class="state_r">')
        t = t[:s] + t[s:e].replace(E31, 'aisatsu6.html') + t[e:]
        head = f'<!-- BUILD: {BUILD} -->\n<meta name="robots" content="noindex,nofollow">\n<script>window.dataLayer=[];window.gtag=function(){{}};window.ytag=function(){{}};window.yjDataLayer=[];window.ga=function(){{}};document.documentElement.classList.add("kg-sub","kg-free");</script>\n'
        t = t.replace('<head>', '<head>\n' + head, 1)
        i = t.index('</head>')
        t = t[:i] + '<!-- kg-service start -->\n<style>\n' + css + '</style>\n<script>\n' + js + '</script>\n<!-- kg-service end -->\n' + t[i:]
        left = [x for x in re.findall(r'gtag/js|google-analytics|ytag\.js|beacon|ec-optimizer', t)]
        open(f, 'w', encoding='utf-8').write(t)
        open(f'src/body_entries{n}.html', 'w', encoding='utf-8').write(BODY[n])
        print(f, len(t), '外したscript', cnt[0], '残り', left)
