# 先方の 2026-12-22 00:35〜03:09 の指示を反映した見本（build_l.py）
#   mochu5（34）名前が異なる2種類の案内を追記／noshi9（29）ご指定方法を画像 60233047 の形に・包装紙を同じ大きさに
#   nagare7（2）見出し・説明文の削除・中央ぞろえ／tesage7（36）写真と「無料」の枠を入れ替え・トラックを大きく
#   cashback6（7）下部の電話バナーと文を削除／point6（227）画像 60233196・198・199 の形に
#   chumon5（8）画像 60233363〜365 の形に／soryo7（42）よくあるご質問を削除・画像 60233617・618 の形に
# 本番の生HTMLは要らない。1つ前の見本（sp/*.html）と body_entries*.html の両方に同じ書き換えをする。変えるのはスマホ側だけ。
# 使い方：python3 build_l.py（このフォルダで。先に kgs.css へ l_add.css を足しておく。書き換え前の材料は body_entries*_vN.html）
import re, os
D = os.path.dirname(os.path.abspath(__file__)); SP = os.path.join(D, '../../sp')
BUILD = 'kgs-sample 2026-12-22 design-l'
H = 'https://koudengaesi-e-shop.net'
def I(d, c='kgl-i', v=24): return f'<svg class="{c}" viewBox="0 0 {v} {v}" aria-hidden="true">{d}</svg>'
def one(t, a, b, rx=False):
    n = len(re.findall(a, t, re.S)) if rx else t.count(a)
    assert n == 1, (n, a[:70])
    return re.sub(a, lambda m: b, t, count=1, flags=re.S) if rx else t.replace(a, b)
def sp_only(t, f):   # スマホ側（.kgs-pconly の後ろの .kgs-sponly）だけを書き換える
    m = list(re.finditer(r'<div class="kgs-sponly[^"]*" style="display:none">\n', t)); assert len(m) == 1, len(m)
    i = m[0].start(); return t[:i] + f(t[i:])

GIFT = '<rect x="3" y="8" width="18" height="4.500"/><path d="M5 12.500V21h14v-8.500M12 8v13M12 8H8.300a2.400 2.400 0 1 1 2-3.700zM12 8h3.700a2.400 2.400 0 1 0-2-3.700z"/>'
NOTE = '<path d="M5 3.500h14v12L14.500 20.500H5zM8.500 9h7M8.500 13h4"/>'
PEN = '<path d="M4 20.500l1-4.500L16 5l3.500 3.500L8.500 19.500zM13.500 7.500 17 11M12 20.800h8.500"/>'
BOX = '<path d="M12 2.800 4 7.200v9.600l8 4.400 8-4.400V7.200zM4 7.200l8 4.500 8-4.500M12 11.700v9.500"/>'
MAIL = '<rect x="3" y="5.500" width="18" height="13.500" rx="1"/><path d="m3.500 6.500 8.500 7 8.500-7"/>'
INFO = '<circle cx="12" cy="12" r="9"/><path d="M12 11v5.500M12 7.600v.1"/>'
WARN = '<circle cx="12" cy="12" r="9"/><path d="M12 7v6M12 16.400v.1"/>'

# ---------- のし・包装紙 ----------
rows = [('のし紙の種類を選択', '黒白・蓮入り藍銀・黄白・デザイン掛け紙', GIFT), ('表書き（のし上）を選択', '志・満中陰志・偲び草など', NOTE), ('のし下のお名前を記入', '喪主様・喪家の苗字', PEN),
        ('包装紙を選択', 'ご希望の包装紙をご指定ください。', BOX), ('挨拶状を選択', 'ご希望の挨拶状をご指定ください。', MAIL)]
NS = '<div class="kgs-sponly" style="display:none">\n<ol class="kgl-st kgl-ns">\n' + ''.join(f'<li><i>{i+1}</i><span><b>{t}</b><small>{x}</small></span>{I(s)}</li>\n' for i, (t, x, s) in enumerate(rows)) + '</ol>\n'
NS += f'<div class="kgl-bx"><b>{I(INFO)}その他のご指定について</b><dl><dt>選択項目にない表書き</dt><dd>備考欄にご希望の表書きをご記入ください。</dd><dt>名前入り挨拶状・手提げ袋</dt><dd>詳細につきましては、カート内の通信欄にてご指定ください。</dd></dl></div>\n</div>\n'
def noshi(t):
    m = re.search(r'<h4 class="m_choden2">掛け紙\(のし\)・包装紙のご指定方法</h4>.*?カート内の通信欄でご連絡ください。</p>\n', t, re.S); assert m
    t = one(t, m[0], '<div class="kgs-pconly">\n' + m[0] + '</div>\n' + NS)
    t = one(t, '<div class="kgs-wrap kgs-sponly"', '<div class="kgs-wrap kgl-eq kgs-sponly"')
    t, n = re.subn(r'img/wrap-([a-e])\.jpg', r'img/wrap2-\1.jpg', t); assert n == 5   # 柄の部分を5種類とも同じ大きさにそろえた画像
    return one(t, '<div class="kgs-wide">', '<div>')

# ---------- 喪中はがき ----------
def mochu(t):
    a = '着手から仕上がりまでの時間は2～4週間となります。</p>\n'
    return one(t, a, a + '<p class="kgs-sponly" style="display:none">また、お名前が異なる2種類の喪中ハガキの作成も可能ですので、ご相談ください。</p>\n')

# ---------- ご注文の流れ ----------
def nagare(t):
    def f(s):
        s = one(s, '<span class="kgs-lb">選べるご注文方法</span>', '<span class="kgs-lb">選べる4つの注文方法</span>')
        s = one(s, '<h3 class="m_choden">選べるご注文方法</h3>', '<h3 class="m_choden">選べる4つの注文方法</h3>')
        s = one(s, r'<p>当店では、<a [^>]*>4種類のご注文方法</a>がございます。.*?いたしております。</p>\n', '', True)
        return one(s, 'class="kgs-care kgs-care-last"', 'class="kgs-care kgs-care-last kgl-c"')
    return sp_only(t, f)

# ---------- 手提げ袋 ----------
def tesage(t):
    def f(s):
        o = re.search(r'<div class="kgx-offer">.*?</p></div>\n', s, re.S)[0]; g = re.search(r'<div class="kgx-img kgx-bag">.*?</div>\n', s, re.S)[0]
        assert o + g in s
        s = one(s, o + g, g + o)
        a = '<b>先様への直接配送</b><div><span class="kgx-ic">'
        return one(s, a, a.replace('kgx-ic', 'kgx-ic kgl-van'))
    return sp_only(t, f)

# ---------- キャッシュバック ----------
def cashback(t):
    return sp_only(t, lambda s: one(s, r'<p>お届け先が多い場合は、<a .*?お気軽にご連絡ください。</p>\n<div class="kgs-mid"><a href="tel:0120994527">.*?</a></div>\n', '', True))

# ---------- ポイント ----------
COINS = '<circle cx="8" cy="7.500" r="4.700"/><path d="M8 5.300v4.400M14 10.200a5 5 0 1 1-3.300 6"/><path d="M15.300 13v4.200"/>'
WAL = '<path d="M4 6.500 16.500 3v3.500M4 6.500h15.500V20H4zM19.500 10.500H15a2.700 2.700 0 0 0 0 5.400h4.500M15.300 13.200h.1"/>'
PHN = '<rect x="7" y="3" width="10" height="18" rx="2"/><path d="M11.700 17.500h.6"/>'
CAL = '<rect x="3.500" y="5" width="17" height="15.500" rx="1"/><path d="M8 2.800v4M16 2.800v4M3.500 9.800h17M7.500 13.300h1.500M11.300 13.300h1.500M15 13.300h1.500M7.500 16.700h1.500M11.300 16.700h1.500M15 16.700h1.500"/>'
OK = '<circle cx="12" cy="12" r="9"/><path d="m7.800 12.300 3 3 5.500-6"/>'
NG = '<circle cx="12" cy="12" r="9"/><path d="M8 12h8"/>'
C = '<circle class="c" cx="24" cy="24" r="21"/>'
P4 = [('クレジット<br>カード', C + '<rect class="w" x="6" y="12" width="36" height="24" rx="3"/><path class="d" d="M6 17.500h36v4H6z"/><path d="M11 29h10M33 29h4"/>'),
      ('銀行振込', C + '<path class="w" d="M6 18 24 7l18 11zM9 37h30v4H9z"/><path class="g" d="M11 21h5v13h-5zM21.500 21h5v13h-5zM32 21h5v13h-5z"/><path d="M8 18h32M10 37.200h28"/>'),
      ('郵便振替', C + '<path class="w" d="M14 6h20v20H14z"/><path d="M18 12h12M18 17h8"/><path class="w" d="M6 18.500V41h36V18.500L24 32z"/><path d="M6 41l13.500-12M42 41 28.500 29"/>'),
      ('コンビニ決済', C + '<path class="w" d="M9 20h30v21H9z"/><path class="g" d="M9 8h30l3 10c0 5-7 5-7.500 0-.5 5-6.800 5-7 0-.3 5-6.700 5-7 0-.3 5-6.600 5-7 0C13 23 6 23 6 18z"/><path class="w" d="M13 27h9v8h-9zM27 27h8v14h-8z"/>')]
P3 = [('電話注文', C + '<path class="w" d="M13 7c-4 2-6 5-5 10 2 11 12 21 23 24 5 1 8-1 10-5l-8-7-5 4c-5-2-10-7-12-12l4-5z"/><path d="M27 13c4 1 7 4 8 8M28 6c7 1 13 7 14 14"/>'),
      ('FAX注文', C + '<path class="w" d="M14 7h20v11H14z"/><rect class="g" x="6" y="18" width="36" height="17" rx="2"/><path class="w" d="M13 28h22v13H13z"/><path d="M18 33h12M18 37h8M36 23h.1"/>'),
      ('Excel注文', C + '<rect class="w" x="17" y="7" width="26" height="33" rx="1"/><path class="g" d="M17 7h26v7H17z"/><path d="M17 23h26M17 31.500h26M34 14v26"/><rect class="d" x="5" y="16" width="19" height="17" rx="1"/><path style="stroke:#fff;stroke-width:2.300" d="m11 20.500 7 8M18 20.500l-7 8"/>')]
def cell(x): return ''.join(f'<span>{I(d, "kgl-i", 48)}<em style="font-style:normal">{t}</em></span>' for t, d in x)
def eq(h, ic, a, b, x): return f'<div class="kgl-bx"><b>{I(ic)}{h}</b><div><div class="kgl-eq2"><span>{a}</span><i>→</i><span>{b}</span></div><p class="kgl-cp">{x}</p></div></div>\n'
def point(t):
    def f(s):
        s = one(s, '<div class="kgs-sponly kgx" ', '<div class="kgs-sponly kgx kgl-pt" ')
        s = one(s, r'<div class="kgx-pc"><b>ポイントを貯める</b>.*?(?=<div class="kgx-exs">)',
                eq('ポイントを貯める', COINS, '100円', '1pt', '税込販売価格100円につき1ポイント付与') + eq('ポイントを使う', WAL, '100pt', '100円', '次回のお買い物からご利用いただけます。'), True)
        s = one(s, r'<p class="kgx-minor">(?:(?!</p>).)*保有ポイントの確認</p>.*?延長される場合がございます。</p>\n',
                f'<div class="kgl-ck"><div class="kgl-ckh"><span>{I(PHN)}</span><div><b>保有ポイントの確認</b><p>マイページからご確認いただけます。</p></div></div><div class="kgl-pa"><span>ログイン</span><i>›</i><span>マイページ</span><i>›</i><span>ポイント</span></div></div>\n'
                f'<div class="kgl-ex"><b>{I(CAL)}ポイントの有効期限</b><p>最終ご注文日から</p><p><strong>24</strong>カ月（2年間）</p></div>\n'
                '<p>最後にご注文いただいた日を基準として有効期限が設定されます。ポイントの利用・加算の有無は問いません。</p>\n'
                '<p class="kgl-sm">※2年間ご注文がない場合はポイントが失効します。キャンペーンなどにより有効期限が延長される場合がございます。</p>\n', True)
        return one(s, r'<div class="kgx-el">.*?エクセル注文書からのご注文</p></div></div>\n',
                f'<div class="kgl-bx"><b>{I(OK)}ポイント付与対象</b><div><p class="kgl-hd">会員登録済みのお客様のインターネット注文</p><div class="kgl-ig">{cell(P4)}</div></div></div>\n'
                f'<div class="kgl-bx"><b>{I(NG)}ポイント付与対象外</b><div><div class="kgl-ig kgl-3">{cell(P3)}</div><p class="kgl-ft">上記のご注文方法ではポイントは付与されません。</p></div></div>\n', True)
    return sp_only(t, f)

# ---------- 4種のご注文方法 ----------
XLS = '<path d="M8 6V2.500h8.500L21 7v12.500h-5.500M16.500 2.500V7H21"/><path d="M3 6h12.500v15.500H3zM6 11l5 6M11 11l-5 6M15.500 11H18M15.500 14H18M15.500 17H18"/>'
PDF = '<path d="M5 9V2.500h9.500L19 7v2M14.500 2.500V7H19M5 17v4.500h14V17M2.500 9h19v8h-19z"/><path style="stroke-width:1.100" d="M6 15v-4h1.400a1.200 1.200 0 0 1 0 2.400H6M10.500 11v4h1a2 2 0 0 0 0-4zM18 11h-2.700v4M15.300 13h2.200"/>'
DL = '<path d="M12 3.500v11M7.500 10.500l4.500 4.500 4.500-4.500M3.500 15v5.500h17V15"/>'
EXT = '<path d="M10 5H4.500v14.500H19V14M14 3.500h6.500V10M20 4l-9 9"/>'
PRT = '<path d="M7 8V3.500h10V8M7 17H3.500V8h17v9H17M7 13.500h10v7H7z"/>'
CLIP = '<path d="M6 4.500h12v17H6zM9 3h6v3H9zM9 11h6M9 15h6"/>'
def chumon(t):
    def f(s):
        def st(m): return '<ol class="kgl-st">\n' + re.sub(r'<li><i class="kgs-n">(\d\d)</i>(.*?)</li>', r'<li><i>\1</i><span>\2</span></li>', m[1]) + '</ol>\n'
        s, n = re.subn(r'<ol class="kgs-fl">\n(.*?)</ol>\n', st, s, flags=re.S); assert n == 3
        s = one(s, 'お届先情報の入力', 'お届け先情報の入力')
        for key, cls, ic, end, label in (('order-Excel', ' kgl-gr', XLS, DL, 'Excel注文用紙をダウンロード'), ('orderFAX', '', PDF, EXT, 'FAX注文用紙を開く（PDF）')):
            m = re.search(r'<div class="kgs-panel"><b>([^<]+)</b><p>([^<]+)</p><a class="kgs-btn[^"]*" href="([^"]*%s[^"]*)">[^<]+</a>\n</div>\n(<ol class="kgl-st">.*?</ol>\n)' % key, s, re.S); assert m, key
            s = one(s, m[0], f'<div class="kgl-pn"><b>{m[1]}</b><p>{m[2]}</p></div>\n{m[4]}<a class="kgl-bt{cls}" href="{m[3]}">{I(ic)}<span>{label}</span>{I(end)}</a>\n')
        m = re.search(r'<div class="kgs-contact"><span>Excel注文送信先</span>(<a [^>]*>[^<]*</a>)</div>\n<p class="kgs-small">([^<]*)</p>\n', s); s = one(s, m[0], f'<div class="kgl-ct"><b>{I(MAIL)}Excel注文送信先</b>{m[1]}</div>\n<p class="kgl-nt">{m[2]}</p>\n')
        m = re.search(r'<div class="kgs-contact"><span>FAX番号</span><b>([\d-]+)</b></div>\n<p class="kgs-small">([^<]*)</p>\n', s); s = one(s, m[0], f'<div class="kgl-ct"><b>{I(PRT)}FAX番号</b><strong>{m[1]}</strong></div>\n<p class="kgl-nt">{m[2]}</p>\n')
        # お電話：内容はそのまま、見出しと案内の形をそろえる
        m = re.search(r'<div class="kgs-contact kgs-left"><span>([^<]*)</span>(<ul class="kgs-check">.*?</ul>)</div>\n<p class="kgs-small">([^<]*)</p>\n', s); s = one(s, m[0], f'<div class="kgl-bx"><b>{I(CLIP)}{m[1]}</b><div>{m[2]}</div></div>\n<p class="kgl-nt">{m[3]}</p>\n')
        return s
    return sp_only(t, f)

# ---------- 送料 ----------
VAN = '<path d="M9 8h20v20H9zM29 15h7l6 7v6H29zM32.500 18v4.500H40M2 13h5M4 19h3M2 25h5"/><circle cx="16" cy="29.500" r="3.500" style="fill:#F1F1F1"/><circle cx="35" cy="29.500" r="3.500" style="fill:#F1F1F1"/><circle cx="19" cy="14" r="8" style="fill:#F1F1F1"/><path d="m13.500 11.500 1.600 5 1.600-5M13.500 14h3.200M20.500 11h2.500v5.500h-2.500z"/>'
BOXES = '<path d="M24 4l8 4v9l-8 4-8-4V8zM16 8l8 4 8-4M24 12v9M14 20l8 4v9l-8 4-8-4v-9zM6 24l8 4 8-4M14 28v9M34 20l8 4v9l-8 4-8-4v-9zM26 24l8 4 8-4M34 28v9M4 42h40"/>'
HOME = '<path d="M4 21 21 6l17 15M8 18v22h20M33 17v8M29 12V7h4v8M14 24h8v7h-8zM18 24v7M14 27.500h8M23 40v-7h5"/><path d="M36 26l8 3.500v9L36 42l-8-3.500v-9zM28 29.500l8 3.500 8-3.500M36 33v9" style="fill:#F1F1F1"/>'
MX = ('<div class="kgl-sh"><b>送料無料の商品と一括お届けの商品を一緒にご注文の場合</b><div>\n'
      f'<div class="kgl-mx"><span>{I(VAN, "kgl-i", 46)}送料無料</span><i>＋</i><span>{I(BOXES, "kgl-i", 48)}一括お届け</span><i>›</i><span>{I(HOME, "kgl-i", 48)}同じお届け先</span></div>\n'
      '<p>同じお届け先に両方の商品をお送りする場合、商品合計金額が下記の条件に該当すると送料がかかります。</p>\n'
      '<div class="kgl-am"><p>商品合計金額</p><p class="kgl-yn"><strong>11,000円</strong>（税込）未満</p><b>送料がかかります</b></div>\n</div></div>\n')
def soryo(t):
    def f(s):
        k = re.search(r'<a href="(https?:[^"]*/SHOP/K001\.html)">', s)[1]
        s = one(s, r'<div class="kgs-box"><b>送料無料の商品と一括お届けの商品を.*?</p></div>\n', MX, True)
        s = one(s, r'<div class="kgs-box"><b>北海道・沖縄県へのお届けについて</b>.*?</p></div>\n',
                f'<div class="kgl-sh"><b>北海道・沖縄県へのお届けについて</b><div>\n<div class="kgl-wn"><b>{I(WARN)}追加送料について</b><p>追加送料はカートや注文メールに自動反映されません。</p></div>\n'
                f'<p>追加送料をカートに入れていただくか、ご注文後にメールでご連絡いたします。</p>\n<a class="kgl-go" href="{k}">追加送料をカートに入れる</a>\n</div></div>\n', True)
        s = one(s, r'<a id="faq" name="faq"></a>\n<h3 class="kgs-bar">よくあるご質問</h3>\n<div class="kgs-faq">.*?</dl></div>\n', '', True)
        s = one(s, r'<li class="kgs-l1 kgs-solo kgs-last"><a href="#faq">.*?</li>\n', '', True)
        return one(s, '<li class="kgs-l1 kgs-solo"><a href="#fees">', '<li class="kgs-l1 kgs-solo kgs-last"><a href="#fees">')
    return sp_only(t, f)

JOBS = [(34, 'mochu4', 'mochu5', mochu), (29, 'noshi8', 'noshi9', noshi), (2, 'nagare6', 'nagare7', nagare), (36, 'tesage6', 'tesage7', tesage), (7, 'cashback5', 'cashback6', cashback),
        (227, 'point5', 'point6', point), (8, 'chumon4', 'chumon5', chumon), (42, 'soryo6', 'soryo7', soryo)]
SRC = {34: 1, 29: 5, 2: 3, 36: 3, 7: 3, 227: 2, 8: 2, 42: 4}   # 書き換え前の材料の版

if __name__ == '__main__':
    rd = lambda p: open(p, encoding='utf-8').read()
    add = rd(f'{D}/l_add.css'); assert add.strip() in rd(f'{D}/kgs.css')
    for n, a, b, f in JOBS:
        t = rd(f'{SP}/{a}.html')
        i = t.index('<div class="free kgs'); j = t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i)
        t = t[:i] + f(t[i:j]) + t[j:]
        s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); assert e < t.index('<!-- kg-service end -->')
        t = t[:e] + add + t[e:]
        t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} {b} -->', t, count=1); assert k == 1
        x = f(rd(f'{D}/body_entries{n}_v{SRC[n]}.html'))
        for y in (t[i:t.index('<!-- ENTRY-PAGE CONTENT-AREA END')], x):
            for tg in ('div', 'ol', 'li', 'span', 'svg', 'b', 'i', 'p', 'dl', 'dt', 'dd', 'a', 'strong', 'small', 'em'):
                if len(re.findall(r'<%s\b' % tg, y)) != len(re.findall(r'</%s>' % tg, y)): print('タグの数', b, tg, len(re.findall(r'<%s\b' % tg, y)), len(re.findall(r'</%s>' % tg, y)))
        open(f'{SP}/{b}.html', 'w', encoding='utf-8').write(t)
        open(f'{D}/body_entries{n}.html', 'w', encoding='utf-8').write(x)
        print(b, 'ok')
