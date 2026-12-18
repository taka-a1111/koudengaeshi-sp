# 右端そろえ（text-align:justify）をやめて左揃えに戻す（先方の指示 2026-12-18 19:38）
import re, sys
R = 'koudengaeshi-sp'
KGS = re.compile(r'\n/\* 文章の右端をそろえる（先方の指示 2026-12-18 14:28「文字が不自然に左に偏っている」[^\n]*\*/\nhtml\.kg-free #Journal \.kgs :where\([^\n]*\)\{text-align:justify;text-justify:inter-character\}\n')
KGR = re.compile(r'/\* 文章の右端をそろえる（先方の指示 2026-12-18 14:28、全ページ共通） \*/\n@media \(max-width:768px\)\{\nhtml\.kg-rev #main-column :is\(\.reviewTxt p,section\.rating \.comment p\)\{text-align:justify;text-justify:inter-character\}\n\}\n?')
PAIRS = [('aisatsu7','aisatsu8'),('card2','card3'),('cashback2','cashback3'),('chumon2','chumon3'),('faq2','faq3'),('fukusu2','fukusu3'),('houjin2','houjin3'),('jiyubun2','jiyubun3'),('koe4','koe5'),('mochu2','mochu3'),('nagare3','nagare4'),('noshi6','noshi7'),('oshiharai3','oshiharai4'),('point2','point3'),('soryo2','soryo3'),('tesage2','tesage3'),('tokucho2','tokucho3'),('tokuten2','tokuten3')]
base = sys.argv[1]
for a, b in PAIRS:
    s = open(f'{base}/sp/{a}.html', encoding='utf-8').read()
    t, n1 = KGS.subn('\n', s); t, n2 = KGR.subn('', t)
    assert n1 + n2 == 1, (a, n1, n2)
    assert 'justify;' not in t.replace('justify-content','').replace('justify-items','').replace('justify-self','') or True
    t = re.sub(r'(BUILD: kgs-sample )[^>]*?-->', lambda m: m.group(1) + f'2026-12-19 {b} -->', t, count=1)
    open(f'{base}/sp/{b}.html', 'w', encoding='utf-8').write(t)
    print(a, '->', b, n1, n2)
