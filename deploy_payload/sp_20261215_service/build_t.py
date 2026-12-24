# 「ご注文のご案内」の一覧ページ（categories/1242）の見本 annai1（2026-12-24）。使い方：python3 build_t.py 本番のHTML
#   今のページは5ページ分の本文を全部つなげて出している。スマホだけ、5ページへのカードの一覧にする（PCは今のまま）
#   「ご注文の流れ」の本文は、見本ではPC用（改装前）の本文に戻しておく（本番の直しは ../honban_20261224b）
import re, sys
sys.path.insert(0, '../honban_20261224b')
import build_b as BB
BB.BUILD = 'kgs-sample 2026-12-24 design-t annai1'
H = 'https://koudengaesi-e-shop.net/hpgen/HPB/entries/'
C = [(229, 'ショッピングガイド', 'ご注文・お支払い・送料・納期を、1ページにまとめています。', '<path d="M12 6.5C10 5 7 4.5 3.5 4.7v13.6c3.5-.2 6.5.3 8.5 1.8 2-1.5 5-2 8.5-1.8V4.7C17 4.5 14 5 12 6.5zM12 6.5v13.6"/>'),
     (1, '初めてのお客様へ', '店主よりのご挨拶と、当店のサービスをご案内しています。', '<circle cx="12" cy="8" r="3.8"/><path d="M4.5 20.500c.5-4.3 3.5-6.5 7.5-6.5s7 2.2 7.5 6.5"/>'),
     (2, 'ご注文の流れ', '納期と、ご注文からお届けまでの流れをご案内しています。', '<path d="M2.5 6.5h11v10h-11zM13.5 10h4l4 3.500v3h-8z"/><circle cx="7" cy="17.8" r="1.9"/><circle cx="17.2" cy="17.8" r="1.9"/>'),
     (3, 'お支払い方法', 'お支払い方法と、領収書の発行についてご案内しています。', '<rect x="2.5" y="5" width="19" height="14" rx="1.6"/><path d="M2.5 9.500h19M6 15h4"/>'),
     (5, '特定商取引法に基づく表記', '販売業者、お支払い、お届け、返品などについて記載しています。', '<path d="M6 3h8.500L18.5 7v14H6zM14.5 3v4h4M9 11.500h6.5M9 14.5h6.5M9 17.500h4"/>')]
V = '<div class="kgv">\n' + ''.join(f'<a class="kgv-c" href="{H}{n}.html"><span class="kgv-h"><i>{i:02d}</i><b>{t}</b></span><span class="kgv-b"><svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg><span>{s}</span></span><span class="kgv-g">詳しく見る</span></a>\n' for i, (n, t, s, p) in enumerate(C, 1)) + '</div>\n'
if __name__ == '__main__':
    import os; d = os.getcwd(); os.chdir('../honban_20261224b')   # lists.py は自分のフォルダからの相対の場所で本文を読む
    from lists import splice, V as BODY
    os.chdir(d)
    t = splice(open(sys.argv[1], encoding='utf-8').read(), {2: BODY['orig'][2]}); assert 'kg-service' not in t
    open('/tmp/c1242_src.html', 'w', encoding='utf-8').write(t)
    BB.page('/tmp/c1242_src.html', '../../sp/annai1.html', '"kg-sub","kg-free"', None, open('t_add.css', encoding='utf-8').read() + open('fix_x.css', encoding='utf-8').read(), '')
    o = open('../../sp/annai1.html', encoding='utf-8').read(); m = re.search(r'<div id="JournalList">\s*<h1>.*?</h1>\s*', o, re.S); o = o[:m.end()] + V + o[m.end():]
    open('../../sp/annai1.html', 'w', encoding='utf-8').write(o)
