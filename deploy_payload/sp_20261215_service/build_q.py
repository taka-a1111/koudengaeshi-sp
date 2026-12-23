# 先方の 2026-12-23 15:58〜16:04 の指示を反映した見本（build_q.py。build_p.py のあとに動かす）
#   cashback10（7）割引率の表の画像をほかのコンテンツと同じ幅に、「お支払い方法別のご利用方法」の見出しを「ご注文・お支払い前にご確認ください。」と同じ大きさに（q_add.css だけ）
#   aisatsu12（31）3章のサイズの1行を削除、2章（4）〜（7）のサイズを記載
# 使い方：python3 build_q.py（先に kgs.css へ q_add.css を足しておく。書き換え前の材料は kgs_v22.css・body_entries31_v6.html・7_v5.html）
import re
from build_l import one, D, SP
BUILD = 'kgs-sample 2026-12-23 design-q'
SIZE = '<span>閉じた状態：縦21cm×横10.5cm</span><span>開いた状態：縦21cm×横17cm</span>'
def aisatsu(t):
    t = one(t, '<p class="kgo-nt">サイズ：閉じた状態で縦21cm×横10.5cm、開いた状態で縦21cm×横17cm</p>\n', '')
    t, n = re.subn('<span class="kgs-tbd">（確認のうえ記載します）</span>', SIZE, t); assert n == 4, n
    return t
JOBS = [(7, 'cashback9', 'cashback10', lambda t: t, 5), (31, 'aisatsu11', 'aisatsu12', aisatsu, 6)]
if __name__ == '__main__':
    rd = lambda p: open(p, encoding='utf-8').read()
    Q = rd(f'{D}/q_add.css'); assert Q.strip() in rd(f'{D}/kgs.css')
    for n, a, b, f, v in JOBS:
        t = rd(f'{SP}/{a}.html'); i = t.index('<div class="free'); j = t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i); t = t[:i] + f(t[i:j]) + t[j:]
        s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); assert e < t.index('<!-- kg-service end -->'); t = t[:e] + Q + t[e:]
        t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} {b} -->', t, count=1); assert k == 1, b
        open(f'{D}/body_entries{n}.html', 'w', encoding='utf-8').write(f(rd(f'{D}/body_entries{n}_v{v}.html')))
        open(f'{SP}/{b}.html', 'w', encoding='utf-8').write(t); print(b, end=' ')
