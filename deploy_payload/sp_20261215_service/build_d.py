# 残りのサービス説明ページの見本（2026-12-18）。今の本文をそのまま使い、共通デザイン（kgs.css）の印を付けるだけ。
# 文章・画像・リンクは変えない（check_e.py で照合）。PCの見た目はほぼ今のまま。
import re, sys
from bs4 import BeautifulSoup, Comment, NavigableString
from build_b import page
import build_b
BUILD = 'kgs-sample 2026-12-18 rest1'
OUT = {206: 'faq', 231: 'tokucho', 36: 'tesage', 42: 'soryo', 232: 'jiyubun', 34: 'mochu', 233: 'tokuten', 7: 'cashback', 227: 'point', 33: 'card', 60: 'houjin'}
ZEN = '１２３４５６７８９'

def convert(src):
    t = open(src, encoding='utf-8').read().replace('\r\n', '\n')
    s = t.index('<div class="journal-cont">') + len('<div class="journal-cont">'); e = t.index('<div class="state_r">')
    soup = BeautifulSoup('<div id="kgsroot">' + t[s:e].rstrip()[:-6] + '</div>', 'html.parser')
    root = soup.select_one('#kgsroot')
    # 本文の入れ物に kgs を付ける（div.free が無ければ包む）
    fr = root.select_one('div.free')
    if fr is None:
        fr = soup.new_tag('div', attrs={'class': 'free'}); [fr.append(c.extract()) for c in list(root.children)]; root.append(fr)
    fr['class'] = fr.get('class', []) + ['kgs']
    # 目次：番号の枠と文字に分ける（PCは今と同じ文字のまま。番号はスマホだけ CSS で出す）
    for i, li in enumerate(root.select('#menu_left li')):
        a = li.find('a')
        if not a: continue
        txt = a.get_text().strip(); m = re.match(r'([１-９])．\s*(.*)$', txt)
        n = ZEN.index(m[1]) + 1 if m else i + 1
        if txt.startswith('（'):  # （１）などは前の項目の小項目（目次の＋で開く）
            li['class'] = ['kgs-l2']; continue
        n = len(root.select('#menu_left li.kgs-l1')) + 1 if not m else n
        a.clear()
        no = soup.new_tag('span', attrs={'class': 'kgs-no', 'data-n': str(n)})
        if m: no.string = m[1] + '．'
        lb = soup.new_tag('span', attrs={'class': 'kgs-lb'}); lb.string = m[2] if m else txt
        a.append(no); a.append(lb)
        li['class'] = ['kgs-l1']
    for li in root.select('#menu_left li.kgs-l1'):
        nx = li.find_next_sibling('li')
        if not (nx and 'kgs-l2' in nx.get('class', [])): li['class'] += ['kgs-solo']
    lis = root.select('#menu_left li')
    if lis: lis[-1]['class'] = lis[-1].get('class', []) + ['kgs-last']
    # ページトップへ
    for a in root.find_all('a', href='#'):
        if 'ページトップ' in a.get_text() and a.parent.name == 'div': a.parent['class'] = a.parent.get('class', []) + ['kgs-up']
    # 見出しの直後や本文中の裸の文（<br>で区切られた文）を段落にまとめる（スマホの行間・余白をそろえるため）
    for box in [root, fr] + root.select('div.contents-readarea, div.situmon'):
        kids = list(box.children); run = []
        def flush():
            if any((isinstance(x, NavigableString) and x.strip()) or getattr(x, 'name', None) in ('b', 'a', 'font', 'span', 'strong') for x in run):
                p = soup.new_tag('div', attrs={'class': 'kgs-txt'}); run[0].insert_before(p); [p.append(x.extract()) for x in run]
            run.clear()
        for k in kids:
            if isinstance(k, Comment): continue
            if isinstance(k, NavigableString) or k.name in ('b', 'a', 'font', 'span', 'strong', 'br', 'i'):
                run.append(k)
            else: flush()
        flush()
    # ◇や※で始まる行が<br>で並んだ段落は、箇条書き（ul.kgs-list）にする。文字はそのまま
    for blk in root.select('p, div.kgs-txt'):
        lines, cur = [], []
        for c in list(blk.children):
            if getattr(c, 'name', None) == 'br': lines.append(cur); cur = []
            else: cur.append(c)
        lines.append(cur)
        txt = lambda L: ''.join(x.get_text() if hasattr(x, 'get_text') else str(x) for x in L).strip()
        L = [l for l in lines if txt(l)]
        if len(L) < 2 or not all(txt(l)[:1] in '◇※' for l in L): continue
        ul = soup.new_tag('ul', attrs={'class': 'kgs-list'})
        for l in L:
            li = soup.new_tag('li'); mk = soup.new_tag('i', attrs={'class': 'kgs-m'}); t0 = txt(l)[0]; mk.string = t0; li.append(mk)
            done = False
            for x in l:
                x = x.extract() if hasattr(x, 'extract') else x
                if not done and isinstance(x, NavigableString) and x.strip():
                    x = NavigableString(x.lstrip()[1:]); done = True
                elif not done and hasattr(x, 'get_text') and x.get_text().strip():
                    tn = x.find(string=lambda y: y.strip())
                    tn.replace_with(NavigableString(tn.lstrip()[1:])); done = True
                li.append(x)
            ul.append(li)
        blk.replace_with(ul)
    # 図の画像（アイコン以外）に印
    for im in root.find_all('img'):
        src = im.get('src', '')
        if re.search(r'i-[QA]\.jpg|icon1\.gif|space\.gif|banner01\.gif', src): continue
        im['class'] = im.get('class', []) + ['kgs-img']
    # div.free の外に本文が続くページ（例 entries/233）もあるので、外側もそのまま返す。外側も kgs の中に入れる
    if True:  # 本文が div.free の外（p の中や閉じ忘れの後）に続くページがあるので、いつも全体を包む
        w = soup.new_tag('div', attrs={'class': 'free kgs'}); fr['class'] = [c for c in fr['class'] if c != 'kgs']
        [w.append(c.extract()) for c in list(root.contents)]; root.append(w)
    return ''.join(str(c) for c in root.contents)

if __name__ == '__main__':
    rd = lambda f: open('src/' + f, encoding='utf-8').read()
    build_b.BUILD = BUILD
    for n, o in OUT.items():
        body = convert(f'e{n}.html')
        page(f'e{n}.html', o + '.html', '"kg-sub","kg-free"', body, rd('kgs.css'), rd('kgs.js'))
        open(f'src/body_entries{n}.html', 'w', encoding='utf-8').write(body)
