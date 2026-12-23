# 先方の 2026-12-23 10:36 の回答を反映した見本（build_p.py。build_o.py のあとに動かす）
#   全ページ：.kgs の指定に残っていた紫をダークグレーに（口コミ koe6 と挨拶状 aisatsu11 には紫が残っていないので版を上げない。のし・包装紙は先方の 11:02 の指示で紫のまま＝noshi11。作り直すときは kgs_v21.css の色を使う）
#   chumon8（8）金色の帯のすぐ下の黒い枠（.kgs-hero）を外す／fukusu6（224）カードを目次に・手順の枠を同じ高さに・「目次へ」
#   jiyubun9（232）注記の「10万円以下」を「10万円未満」に／houjin6（60）公開中の houjin4 の見出しの紫のアイコンをグレーに
# 使い方：python3 build_p.py（先に kgs.css へ p_add.css を足し、紫を置き換えておく。書き換え前の材料は kgs_v21.css・body_entries*_vN.html）
import re
from build_l import one, sp_only, D, SP
from build_n import toc
BUILD = 'kgs-sample 2026-12-23 design-p'
MAP = (('#7A4489', '#34353A'), ('#5E2E6B', '#34353A'), ('#754687', '#34353A'), ('#41214B', '#303236'), ('#8A6A97', '#77777C'), ('#8A7A92', '#808085'))
def grey(u):
    for p, q in MAP: u = re.sub(p, q, u, flags=re.I)
    return u
def chumon(t): return sp_only(t, lambda s: one(one(s, r'<div class="kgs-hero">.*?</div>\n', '', True), '<div id="menuwrap">', '<div id="menuwrap" class="kgp-mt">'))   # 帯と目次の間を空ける
def fukusu(t):
    def f(s):
        s = one(s, r'<div class="kgm-cd">.*?</a>\n</div>\n', toc([('hukusuuatesaki1', 'Excelでご注文'), ('hukusuuatesaki2', 'お届け先一覧をメール等でご送付'), ('hukusuuatesaki3', '当サイトよりご注文'), ('hukusuuatesaki4', 'FAXでご注文')]), True)
        s, n = re.subn('<ol class="kgl-st">', '<ol class="kgl-st kgn-eq">', s); assert n == 3, n
        s, n = re.subn('>注文方法一覧へ</a>', '>目次へ</a>', s); assert n == 4, n
        return s
    return sp_only(t, f)
def jiyubun(t): return sp_only(t, lambda s: one(s, '※10万円以下のご購入金額でも', '※10万円未満のご購入金額でも'))
same = lambda t: t
JOBS = [(3, 'oshiharai7', 'oshiharai8', same), (8, 'chumon7', 'chumon8', chumon), (2, 'nagare9', 'nagare10', same), (224, 'fukusu5', 'fukusu6', fukusu), (206, 'faq5', 'faq6', same),
        (231, 'tokucho6', 'tokucho7', same), (36, 'tesage8', 'tesage9', same), (42, 'soryo8', 'soryo9', same), (232, 'jiyubun8', 'jiyubun9', jiyubun), (34, 'mochu6', 'mochu7', same), (233, 'tokuten7', 'tokuten8', same),
        (7, 'cashback8', 'cashback9', same), (227, 'point8', 'point9', same), (33, 'card5', 'card6', same), (60, 'houjin4', 'houjin6', same)]
SRC = {8: 5, 224: 2, 232: 5}
if __name__ == '__main__':
    rd = lambda p: open(p, encoding='utf-8').read()
    N, PA = rd(f'{D}/n_add.css'), rd(f'{D}/p_add.css'); assert PA.strip() in rd(f'{D}/kgs.css')
    for n, a, b, f in JOBS:
        t = rd(f'{SP}/{a}.html'); i = t.index('<div class="free'); j = t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i); body = t[i:j]
        for p, _ in MAP: assert p.lower() not in body.lower(), (b, p)
        t = t[:i] + f(body) + t[j:]
        s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); k = t.index('<!-- kg-service end -->'); assert e < k
        t = t[:s] + grey(t[s:e] + ('' if '.kgn-eq' in t[s:e] else N) + PA + t[e:k]) + t[k:]
        t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} {b} -->', t, count=1); assert k == 1, b
        if n in SRC:
            z = rd(f'{D}/body_entries{n}_v{SRC[n]}.html'); y = f(z); open(f'{D}/body_entries{n}.html', 'w', encoding='utf-8').write(y)
            for tg in ('div', 'ol', 'ul', 'li', 'span', 'svg', 'b', 'i', 'p', 'a', 'h3'):
                d = [len(re.findall(r'<%s\b' % tg, q)) - len(re.findall(r'</%s>' % tg, q)) for q in (z, y)]
                if d[0] != d[1]: print('タグの数が変わった', b, tg, d)
        open(f'{SP}/{b}.html', 'w', encoding='utf-8').write(t); print(b, end=' ')
