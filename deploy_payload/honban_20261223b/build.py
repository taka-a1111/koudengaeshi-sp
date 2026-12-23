# 本番に入れる3ページの材料（2026-12-23 先方の 10:36 の依頼）。head追記（全ページ共通）には入れず、各フリーページの本文だけに入れる
#   entries/29 のし・包装紙＝見本 noshi11（新しく公開。先方の 11:02 の指示で紫は変えない。PC用に今の本文をそのまま .kgp-pc に残し、スマホ用の見本の本文を足す）／entries/60・232＝公開中の本文の紫をダークグレーに、232 は「10万円未満」に
# 使い方：python3 build.py（../../sp の見本と、公開中の材料 ../honban_20261223 を使う）
import re, os, sys, subprocess, time, hashlib
sys.path[:0] = ['../honban_20261222', '../sp_20261215_service']
from build_p import grey, MAP
import importlib.util
sp = importlib.util.spec_from_file_location('b22', '../honban_20261222/build.py'); b22 = importlib.util.module_from_spec(sp); sp.loader.exec_module(b22)
from playwright.sync_api import sync_playwright
SP = os.path.abspath('../../sp'); PL = 'https://koudengaesi-e-shop.net/pic-labo/'
IMG = {'noshi-main-202612.jpg': 'kg_noshi_main.jpg', 'noshi-hasu-202612.jpg': 'kg_noshi_hasu.jpg', 'noshi-hasunashi-202612.jpg': 'kg_noshi_hasunashi.jpg', 'noshi-kishiro-202612.jpg': 'kg_noshi_kishiro.jpg',
       'noshi-design-202612.jpg': 'kg_noshi_design.jpg', 'noshi-omotegaki-202612.jpg': 'kg_noshi_omotegaki.jpg', 'kgs-washi.jpg': 'kg_washi.jpg', **{f'wrap2-{k}.jpg': f'kg_wrap_{k}.jpg' for k in 'abcde'}}
DAY = '2026-12-23'
def tags(b, n):
    for tg in ('div', 'span', 'a', 'h3', 'h4', 'ul', 'ol', 'li', 'svg', 'dl', 'dt', 'dd', 'b', 'small', 'table'):
        o, c = len(re.findall(r'<%s\b' % tg, b)), len(re.findall(r'</%s>' % tg, b)); assert o == c, (n, tg, o, c)
def save(n, x):
    assert 'vercel' not in x and '¥' not in x; open(f'body_{n}.txt', 'w', encoding='utf-8').write(x)
    print(n, len(x), hashlib.sha256(x.encode()).hexdigest())
def live_pages():
    for n, src in ((60, 'body_60.txt'), (232, 'body_232_note.txt')):
        t = open(f'../honban_20261223/{src}', encoding='utf-8').read(); e = t.index(' end -->'); u = grey(t[:e]) + t[e:]
        for p, _ in MAP: assert p.lower() not in u.lower(), (n, p)
        if n == 232: assert u.count('※10万円以下のご購入金額でも') == 1; u = u.replace('※10万円以下のご購入金額でも', '※10万円未満のご購入金額でも')
        if n == 60:
            a = 'html.kg-free #Journal .kgs h3.houjintitle img{'; assert u.count(a) == 1; u = u.replace(a, a + 'filter:grayscale(1) brightness(.42);')
        save(n, u)
def strip_pc(b):   # 見本の中のPC用の部分（class に kgs-pconly があるもの）を取り除く
    while True:
        m = re.search(r'<(\w+)[^>]*class="[^"]*kgs-pconly[^"]*"[^>]*>', b)
        if not m: return b
        d = 0
        for x in re.finditer(r'<(/?)%s\b[^>]*>' % m[1], b[m.start():]):
            d += -1 if x[1] else 1
            if d == 0: b = b[:m.start()] + b[m.start() + x.end():]; break
        else: raise SystemExit('閉じタグがない')
def old_body():   # 今の本番の本文。before_29.txt は配信HTMLから取ったもの。本番に入れるときは編集画面の値と突き合わせる
    b = open('before_29.txt', encoding='utf-8').read().strip(); c = re.sub(r'<!--.*?-->', '', b, flags=re.S)
    k = len(re.findall(r'<div\b', c)) - len(re.findall(r'</div>', c)); assert k in (0, 1), k
    return b + '\n</div>' * k   # 今の本文は div の閉じ忘れが1つあるので、囲みの中で閉じる
JS = '<script>\n' + open('../sp_20261215_service/kgs.js', encoding='utf-8').read().strip().replace("'#Journal .kgs>.kgs-pconly a[id],#Journal .kgs>.kgs-pconly a[name]'", "'#Journal .kgp-pc a[id],#Journal .kgp-pc a[name]'") + '\n</script>\n'
assert '.kgp-pc a[id]' in JS
def noshi():
    n, f = 29, 'noshi11'; s = subprocess.Popen(['python3', '-m', 'http.server', '8772', '-d', SP], stdout=-3, stderr=-3); time.sleep(1)
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY'], 'bypass': '127.0.0.1'}, args=['--ignore-certificate-errors'])
        t = open(f'{SP}/{f}.html', encoding='utf-8').read(); i = t.index('<!-- kg-service start -->'); css = t[t.index('<style>', i) + 7:t.index('</style>', i)]
        i = t.index('<div class="free'); body = t[i:t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i)]; body = body[:body.index('<div class="state_r">')].rstrip()
        assert body.endswith('</div>'); body = body[:-6].rstrip() + '\n'
        body = strip_pc(body)
        for k, v in IMG.items(): body = body.replace(f'https://koudengaeshi-sp.vercel.app/sp/img/{k}', PL + v)
        pages = []
        for w in (390, 1280):
            g = b.new_context(viewport={'width': w, 'height': 844}, is_mobile=w < 769, ignore_https_errors=True).new_page()
            g.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url or (r.request.resource_type in ('script', 'stylesheet') and 'google' not in r.request.url) else r.abort())
            g.goto(f'http://127.0.0.1:8772/{f}.html', wait_until='domcontentloaded', timeout=60000); g.wait_for_timeout(2000)
            if w < 769:   # 開いたときのクラスも残す
                g.evaluate("[...document.querySelectorAll('.kgs-tg')].slice(0,1).forEach(e=>e.click())"); g.wait_for_timeout(200)
            pages.append(g)
        KEEP = re.compile(r'spsDrawerOpen|TRACKING|kgs-open|kgs-hide|aria-expanded')
        def keep(sel):
            L = b22.split(sel); R = [g.evaluate(b22.TEST, L) for g in pages]; e = [r for x in R for r in x if isinstance(r, str)]; assert not e, e[:3]
            return ','.join(x for x, *h in zip(L, *R) if any(h) or KEEP.search(x))
        out = []; tot = 0
        for h, d in b22.blocks(css):
            if h.startswith(('@media', '@supports')):
                q = [(keep(a), c) for a, c in b22.blocks(d)]; tot += len(q); q = [f'{a}{{{c.strip()}}}' for a, c in q if a]
                if q: out.append(h + '{\n' + '\n'.join(q) + '\n}')
            elif h.startswith('@'): out.append(f'{h}{{{d}}}')
            else:
                a = keep(h); tot += 1
                if a: out.append(f'{a}{{{d.strip()}}}')
        out.append('/* PC：今の本文だけを出す（下のカテゴリ名は、閉じ忘れの div を閉じた分のずれを戻す）。スマホ：見本の本文だけを出す */\n@media (min-width:769px){\nhtml #Journal .free.kgs{display:none!important}\nhtml #Journal .state_r ul{position:relative;left:-10px}\n}\n@media (max-width:768px){\nhtml #Journal .kgp-pc{display:none!important}\n}')
        css2 = '\n'.join(out).replace('https://koudengaeshi-sp.vercel.app/sp/img/kgs-washi.jpg', PL + 'kg_washi.jpg')
        assert 'TRACKING' in css2 and '#contents:has(.kgs)' in css2
        body = ''.join(c if ord(c) < 128 or c.encode('euc_jp', 'ignore') else '&#%d;' % ord(c) for c in body); tags(body, n)
        head = f'<!-- kg-service {n} {DAY} start -->\n<style>\n{css2}\n</style>\n{JS}<!-- kg-service {n} {DAY} end -->\n'
        print('規則', tot, '→', css2.count('{')); open('sp_29.txt', 'w', encoding='utf-8').write(body); save(n, head + '<div class="kgp-pc">\n' + old_body() + '\n</div>\n' + body); b.close()
    s.kill()
if __name__ == '__main__': live_pages(); noshi()
