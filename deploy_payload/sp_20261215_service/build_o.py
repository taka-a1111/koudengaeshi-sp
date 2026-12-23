# 先方の 2026-12-23 00:28〜04:27 の指示を反映した見本（build_o.py。build_n.py のあとに動かす）
#   tokuten7：上に支給画像 60244974／nagare9・noshi11・aisatsu11：囲みの左の線をなくす（ほかのページに同じ囲みはない）
#   jiyubun8（232、公開済みのページ）：「無料で作成いたします」の下に注記／point8（227）：支給画像 60245894〜897 の形
#   aisatsu11（31）：カードタイプの説明を 60245943 の形、紫をダークグレーに、一周忌の説明を画像の下の枠に、備考をよくあるご質問と同じ形に
# 使い方：python3 build_n.py && python3 build_o.py（先に kgs.css へ o_add.css を足しておく）
import re
from build_l import one, sp_only, D, SP
from build_m import E as ENT
BUILD = 'kgs-sample 2026-12-23 design-o'
V = 'https://koudengaeshi-sp.vercel.app/sp/img/'
def ic(p, c=''): return f'<svg class="kgo-i{c}" viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
COIN = '<path d="M2 5.2C2 3.7 4.4 2.6 7.4 2.6s5.4 1.1 5.4 2.6v1.1c0 1.5-2.4 2.6-5.4 2.6S2 7.8 2 6.3z"/><path d="M2 8.6c1 1.2 3 1.8 5.4 1.8s4.4-.6 5.4-1.8v2.6c-1.900.5-3.300 1.600-3.300 3.100-.6.1-1.300.1-2.100.1C4.400 14.400 2 13.300 2 11.800z"/><path d="M2 14c1 1.200 3 1.900 5.400 1.900.7 0 1.400 0 2.100-.1v4.300c-.6.1-1.300.200-2.100.200-3 0-5.400-1.200-5.400-2.700z"/><path d="M11 14.200c0-1.300 2.500-2.300 5.500-2.300s5.500 1 5.500 2.300v.9c0 1.300-2.500 2.300-5.500 2.300S11 16.400 11 15.100z"/><path d="M11 17.300c1.100 1.100 3.100 1.600 5.500 1.600s4.400-.5 5.500-1.600v1.800c0 1.300-2.500 2.300-5.500 2.300S11 20.400 11 19.100z"/>'
I = dict(
 card=ic('<path d="M3.500 4.500h17A1.500 1.500 0 0 1 22 6v2H2V6a1.500 1.500 0 0 1 1.500-1.500zM2 10.500h20V18a1.500 1.500 0 0 1-1.500 1.500h-17A1.500 1.500 0 0 1 2 18z"/><path class="f" d="M5 14h5v2H5zM16.500 14H19v2h-2.500z"/>'),
 bank=ic('<path d="M12 2l10 5.500V9H2V7.500zM4 10.500h2.800V17H4zM8.400 10.500h2.800V17H8.400zM12.800 10.500h2.800V17h-2.800zM17.200 10.500H20V17h-2.800zM3 18h18v1.500H3zM2 20.500h20V22H2z"/>'),
 mail=ic('<path d="M12 1.500l3.200 2.500H18v2.200L22 9v13H2V9l4-2.800V4h2.800z"/><path class="f" d="M7.300 5.500h9.400v7L12 15.700 7.300 12.500z"/><path d="M9 7.500h6v1.300H9zM9 10h6v1.300H9z"/><path class="w" d="M2.600 10.500L12 17l9.400-6.500" style="stroke-width:1.100"/>'),
 shop=ic('<path d="M4 3h16l2.200 6.200c0 1.500-1.200 2.600-2.600 2.600s-2.500-1-2.500-2.300c0 1.300-1.200 2.300-2.600 2.300S12 10.800 12 9.500c0 1.300-1.100 2.300-2.500 2.300S6.900 10.800 6.900 9.500c0 1.300-1.100 2.300-2.500 2.300S1.800 10.700 1.800 9.200z"/><path d="M4 13h16v8.500H4z"/><path class="f" d="M6.500 15h5v3.500h-5zM14 15h3.500v6.500H14z"/>'),
 tel=ic('<path d="M6.900 2.200c.7-.3 1.400 0 1.700.7l1.500 3.600c.200.600.1 1.200-.4 1.600L7.900 9.600c1.300 2.800 3.700 5.200 6.500 6.500l1.500-1.800c.4-.5 1-.6 1.600-.4l3.600 1.500c.7.3 1 1 .7 1.700l-1.100 3.200c-.2.600-.8 1-1.400 1C10.500 21.300 2.700 13.500 2.700 4.700c0-.6.4-1.200 1-1.400z"/><path class="l" d="M13.500 6.600a4.700 4.700 0 0 1 3.900 3.900M13.800 2.800a8.500 8.500 0 0 1 7.400 7.400"/>'),
 fax=ic('<path d="M6 2h12v5H6zM3.500 8h17A1.500 1.500 0 0 1 22 9.500V17h-3.500v-3.500h-13V17H2V9.500A1.500 1.500 0 0 1 3.500 8z"/><path d="M7 15h10v7H7z"/><path class="f" d="M8.800 16.800h6.400V18H8.800zM8.800 19.200h6.400v1.200H8.800zM17.500 10h2v1.300h-2z"/>'),
 cart=ic('<path class="l" d="M1.500 3h3.200l3.200 12.500h11.300" style="stroke-width:2"/><path d="M5.600 5.500H22.500L20.200 14H7.800z"/><path class="w" d="M10.600 8l.7 3.800M14 8v3.800M17.500 8l-.7 3.800" style="stroke-width:1.200"/><circle cx="9.800" cy="19.300" r="2"/><circle cx="17.600" cy="19.300" r="2"/>'),
 truck=ic('<path d="M6 4h9.500v12.500H6zM16.500 8h3.200L23 12v4.500h-6.500z"/><path class="f" d="M18 9.500h1.200l1.900 2.500H18z"/><path class="w" d="M8.800 6.300v4.500h4V6.300" style="stroke-width:1.200"/><path class="l" d="M1.800 6.500h3M.9 10h3.900M1.800 13.500h3" style="stroke-width:1.600"/><circle cx="9.500" cy="17.800" r="2.400" stroke="#F2F2F2" stroke-width="1.200"/><circle cx="18.800" cy="17.800" r="2.400" stroke="#F2F2F2" stroke-width="1.200"/>'),
 book=ic('<path d="M6 2h14a1.500 1.500 0 0 1 1.500 1.500v17A1.500 1.500 0 0 1 20 22H6z"/><circle class="f" cx="13.700" cy="8.800" r="2.600"/><path class="f" d="M9 16.300c0-2.500 2-4 4.700-4s4.700 1.500 4.700 4zM9.500 18.200h8.400v1.200H9.500z"/><path class="l" d="M3 6.500h4.500M3 12h4.500M3 17.500h4.500"/>'),
 wallet=ic('<path d="M3 7l12.500-4.800c.8-.3 1.500.2 1.500 1V6h2.500A1.500 1.500 0 0 1 21 7.500V10h-5.500a3.500 3.500 0 0 0 0 7H21v3a1.500 1.500 0 0 1-1.500 1.500h-15A1.500 1.500 0 0 1 3 20z"/><path d="M15.500 11.300H22v4.400h-6.500a2.200 2.200 0 0 1 0-4.400z"/><circle class="f" cx="16" cy="13.500" r="1"/>'),
 ok=ic('<circle cx="12" cy="12" r="11"/><path class="w" d="M7.500 12.300l3.200 3.200 6-6.300" style="stroke-width:1.700"/>'))
I['coin'] = ic(COIN); I['gold'] = ic(COIN, ' kgo-gd')
XL = f'<img src="{V}icon-excel.png" width="30" height="30" alt="" style="width:70%;height:auto;mix-blend-mode:multiply">'
def ci(k): return f'<em class="kgo-ci">{XL if k == "xl" else I[k]}</em>'
def bx(n, t, body): return f'<div class="kgo-bx"><b><i>{n}</i><span>{t}</span></b><div>{body}</div></div>\n'

def point(t):
    def f(s):
        s = one(s, r'<div class="kgx-g2" style="margin-top:14px">.*?マイページ　›</a></div>\n', '<div class="kgo-mb"><div>' + ci('gold') + '<b>ポイントが貯まる</b><small>次回のお買い物に利用可能</small></div><div>' + ci('book') + '<b>住所入力の手間を削減</b><small>スムーズにご注文</small></div><a href="https://koudengaesi-e-shop.net/_ga/login.cgi">新規会員登録</a><a href="https://koudengaesi-e-shop.net/_ga/login.cgi">マイページ</a></div>\n', True)
        for k, n in (('coin', 'ポイントを貯める'), ('wallet', 'ポイントを使う')):
            s = one(s, r'<div class="kgl-bx"><b><svg(?:(?!</svg>).)*</svg>' + n + '</b>', f'<div class="kgo-bx"><b class="kgo-ih">{I[k]}{n}</b>', True)
        s, n = re.subn('<p class="kgl-cp">', '<p class="kgo-c">', s); assert n == 2
        s = one(s, r'<div class="kgx-flow">.*?</div></div>\n<p>ポイントは、ご注文いただいた商品の出荷後に加算いたします。</p>', '<div class="kgo-bx"><div><div class="kgo-fl"><span>' + ci('cart') + 'ご注文</span><i>›</i><span>' + ci('truck') + '商品出荷</span><i>›</i><span>' + ci('gold') + 'ポイント加算</span></div><p>ポイントは、ご注文いただいた商品の出荷後に加算いたします。</p></div></div>', True)
        g = lambda L: ''.join(f'<span>{ci(k)}{n}</span>' for k, n in L)
        return one(s, r'<div class="kgl-bx"><b><svg(?:(?!</svg>).)*</svg>ポイント付与対象</b>.*?(?=<div class="kgx-warm">)',
            bx('01', 'ポイント付与対象', '<div class="kgo-ig">' + g([('card', 'クレジット'), ('bank', '銀行振込'), ('mail', '郵便振替'), ('shop', 'コンビニ')]) + '</div><p class="kgo-sm">会員登録済みのお客様のインターネット注文</p>')
            + bx('02', 'ポイント付与対象外', '<div class="kgo-ig kgo-3">' + g([('tel', '電話注文'), ('fax', 'FAX注文'), ('xl', 'Excel注文')]) + '</div><p class="kgo-sm">上記のご注文方法ではポイントは付与されません。</p>'), True)
    return sp_only(t, f)

def jiyubun(t): return sp_only(t, lambda s: one(s, '無料<small>で作成いたします</small></p></div>', '無料<small>で作成いたします</small></p><p class="kgo-fn">※10万円以下のご購入金額でも、3,300円（税込）でご利用いただけます。</p></div>'))
def tokuten(t):
    def f(s):
        h = re.match(r'<div class="kgs-sponly[^"]*" style="display:none">\n', s)[0]
        return h + f'<div class="kgm-hero"><img src="{V}tokuten-10man.jpg" width="1440" height="909" alt="10万円以上ご購入のお客様へ。大切な感謝の想いを、よりお得に、より上質に。多くのご注文をいただくお客様へ、心ばかりの感謝を込めて特別な特典をご用意。お得な割引や充実した無料サービスで、大切な香典返しのお手伝いをいたします。"></div>\n' + s[len(h):]
    return sp_only(t, f)

PC, SPO = '<div class="kgs-pconly">\n', '<div class="kgs-sponly" style="display:none">\n'
FQ = [('挨拶状の一部修正', ['行数の変更を伴わない、修正前後各5文字以内の変更は無料で承ります。ご注文時にご相談ください。']),
      ('完全自由文の作成', ['カードタイプ（大）は、ご希望の文章やオリジナル文面での作成も可能です。', '作成料金：3,300円（税込）']),
      ('挨拶状の追加', ['商品1点につき1枚まで無料です。', '追加分は1枚220円（税込）で承ります。', '※追加枚数はご購入点数の半数までとなります。']),
      ('挨拶状の送料', ['商品に同梱する場合は無料です。', '挨拶状のみを配送する場合は、送料・事務手数料として1件715円（税込）を頂戴いたします。', '※北海道・沖縄県は1,650円（税込）']),
      ('自作の挨拶状・メッセージカード', ['お客様ご自身で作成された挨拶状やメッセージカードも無料で同梱いたします。同梱方法はメールにてご案内いたします。'])]
def aisatsu(t):
    a = t.index('<h3 class="m_choden">３．カードタイプ宗教別・名前入り挨拶状</h3>\n'); a = t.index('<ul class="kgs-list">', a); b = t.index('</ul>\n', a) + 6
    new = (bx('01', '挨拶状に記載できる内容', '<p>四十九日の別名や一周忌などの法要名、宗教に合わせた文面をお選びいただけます。</p><div class="kgo-ck">' + ''.join(f'<span>{I["ok"]}{x}</span>' for x in ('法要名', '故人名', '差出人様名', '年月')) + '</div><p class="kgo-sm">赤枠の部分が変更可能な箇所となります。</p>')
           + bx('02', '宗教別に追記できるお名前', '<table class="kgo-tb"><tbody><tr><th>仏教</th><td>戒名</td></tr><tr><th>神道</th><td>諡（おくりな）</td></tr><tr><th>キリスト教</th><td>洗礼名（クリスチャンネーム）</td></tr></tbody></table><p class="kgo-sm">ご希望の場合はご注文時にご連絡ください。</p>')
           + '<p class="kgo-nt">サイズ：閉じた状態で縦21cm×横10.5cm、開いた状態で縦21cm×横17cm</p>\n')
    t = t[:a] + PC + t[a:b] + '</div>\n' + SPO + new + '</div>\n' + t[b:]
    a = t.index('<h4 class="tuiki2"><b>▼ 一周忌</b></h4>\n'); a = t.index('<ul class="kgs-list">', a); b = t.index('</ul>\n', a) + 6; c = t.index('</a>\n', b) + 5
    x = re.search(r'</i>(.*?)</li>', t[a:b], re.S)[1]; y = x.replace('以下の挨拶状', '上記の挨拶状'); assert x != y
    t = t[:a] + PC + t[a:b] + '</div>\n' + t[b:c] + SPO + f'<p class="kgo-fr">{y}</p>\n</div>\n' + t[c:]
    a = t.index('<div class="kgs-acc">\n<a id="aisatsu23"'); b = t.index('<div class="kgs-up"', a)
    faq = ('<a id="aisatsu23" name="aisatsu23"></a>\n<h3 class="m_choden">６．挨拶状に関する備考</h3>\n<div class="kgs-faq kgn-fq">\n<dl>\n' + ''.join(f'<dt>{q}</dt>\n<dd>' + ''.join(f'<p>{p}</p>' for p in A) + '</dd>\n' for q, A in FQ)
           + '</dl>\n</div>\n<p class="kgo-nt">※挨拶状の追加料金・作成料金はカートに表示されないため、後ほどメールにてご案内いたします。</p>\n')
    return t[:a] + PC + t[a:b] + '</div>\n' + SPO + faq + '</div>\n' + t[b:]

JOBS = [(31, 'aisatsu10', 'aisatsu11', aisatsu, 5), (227, 'point7', 'point8', point, 3), (232, 'jiyubun7', 'jiyubun8', jiyubun, 4)]
if __name__ == '__main__':
    rd = lambda p: open(p, encoding='utf-8').read()
    def wr(p, x): open(p, 'w', encoding='utf-8').write(x)
    N, O = rd(f'{D}/n_add.css'), rd(f'{D}/o_add.css'); assert O.strip() in rd(f'{D}/kgs.css')
    def css(t, x):
        s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); assert e < t.index('<!-- kg-service end -->'); return t[:e] + x + t[e:]
    for n, a, b, f, v in JOBS:
        t = rd(f'{SP}/{a}.html'); i = t.index('<div class="free'); j = t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i); t = css(t[:i] + f(t[i:j]) + t[j:], N + O)
        t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} {b} -->', t, count=1); assert k == 1, b
        if b == 'aisatsu11':  # 紫をダークグレーに（このページだけ。本番に入れるときも同じ置き換えをする）
            s, e = t.index('<!-- kg-service start -->'), t.index('<!-- kg-service end -->'); u = t[s:e]
            for p, q in (('#7A4489', '#34353A'), ('#5E2E6B', '#34353A'), ('#41214B', '#303236'), ('#8A6A97', '#77777C'), ('#8A7A92', '#808085')): u = re.sub(p, q, u, flags=re.I)
            t = t[:s] + u + t[e:]
        y = f(rd(f'{D}/body_entries{n}_v{v}.html')); wr(f'{D}/body_entries{n}.html', y); z = rd(f'{D}/body_entries{n}_v{v}.html')
        for tg in ('div', 'ul', 'li', 'span', 'svg', 'b', 'i', 'p', 'a', 'dl', 'dt', 'dd', 'h3', 'h4', 'table', 'em'):
            d = [len(re.findall(r'<%s\b' % tg, q)) - len(re.findall(r'</%s>' % tg, q)) for q in (z, y)]
            if d[0] != d[1]: print('タグの数が変わった', b, tg, d)
        wr(f'{SP}/{b}.html', t); print(b, end=' ')
    for b, n in (('nagare9', 0), ('noshi11', 0), ('tokuten7', 233)):  # まだ先方に案内していない見本に足す
        t = rd(f'{SP}/{b}.html'); assert O.strip()[:40] not in t, b
        if n:
            i = t.index('<div class="free'); j = t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i); t = t[:i] + tokuten(t[i:j]) + t[j:]; wr(f'{D}/body_entries{n}.html', tokuten(rd(f'{D}/body_entries{n}.html')))
        wr(f'{SP}/{b}.html', css(t, O)); print(b, end=' ')
