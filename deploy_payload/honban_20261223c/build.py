# entries/31 挨拶状（見本 aisatsu12）を本番に入れる材料。PC用に今の本文をそのまま .kgp-pc に残し、スマホ用の見本の本文を .free.kgs に足す（../honban_20261223b/build.py と同じ考え方）
# 使い方：python3 build.py → body_31_full.txt（縮める前。表示の基準）。本番に入れるのは shorten.py で作る body_31.txt
import re, os, sys, subprocess, time, importlib.util
sys.path[:0] = ['../sp_20261215_service']
def mod(n, f):
    s = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
b22 = mod('b22', '../honban_20261222/build.py')
SP = os.path.abspath('../../sp'); PL = 'https://koudengaesi-e-shop.net/pic-labo/'
IMG = {'aisatsu-main-202612.jpg': 'kg_aisatsu_main.jpg', 'housho-photo.jpg': 'kg_housho_photo.jpg', 'kgs-washi.jpg': 'kg_washi.jpg'}   # 最後の1つは 29 で登録済み
def strip_pc(b):
    while True:
        m = re.search(r'<(\w+)[^>]*class="[^"]*kgs-pconly[^"]*"[^>]*>', b)
        if not m: return b
        d = 0
        for x in re.finditer(r'<(/?)%s\b[^>]*>' % m[1], b[m.start():]):
            d += -1 if x[1] else 1
            if d == 0: b = b[:m.start()] + b[m.start() + x.end():]; break
        else: raise SystemExit('閉じタグがない')
if __name__ == '__main__':
    from playwright.sync_api import sync_playwright
    JS = '<script>\n' + open('../sp_20261215_service/kgs.js', encoding='utf-8').read().strip().replace("'#Journal .kgs>.kgs-pconly a[id],#Journal .kgs>.kgs-pconly a[name]'", "'#Journal .kgp-pc a[id],#Journal .kgp-pc a[name]'") + '\n</script>\n'; assert '.kgp-pc a[id]' in JS
    f = 'aisatsu12'; s = subprocess.Popen(['python3', '-m', 'http.server', '8772', '-d', SP], stdout=-3, stderr=-3); time.sleep(1)
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY'], 'bypass': '127.0.0.1'}, args=['--ignore-certificate-errors'])
        t = open(f'{SP}/{f}.html', encoding='utf-8').read(); i = t.index('<!-- kg-service start -->'); css = t[t.index('<style>', i) + 7:t.index('</style>', i)]
        i = t.index('<div class="free'); body = t[i:t.index('<!-- ENTRY-PAGE CONTENT-AREA END', i)]; body = body[:body.index('<div class="state_r">')].rstrip(); assert body.endswith('</div>')
        body = strip_pc(body[:-6].rstrip() + '\n')
        for k, v in IMG.items(): body = body.replace(f'https://koudengaeshi-sp.vercel.app/sp/img/{k}', PL + v); css = css.replace(f'https://koudengaeshi-sp.vercel.app/sp/img/{k}', PL + v)
        pages = []
        for w in (390, 1280):
            g = b.new_context(viewport={'width': w, 'height': 844}, is_mobile=w < 769, ignore_https_errors=True).new_page()
            g.route('**/*', lambda r: r.continue_() if '127.0.0.1' in r.request.url or (r.request.resource_type in ('script', 'stylesheet') and 'google' not in r.request.url) else r.abort())
            g.goto(f'http://127.0.0.1:8772/{f}.html', wait_until='domcontentloaded', timeout=60000); g.wait_for_timeout(2000); pages.append(g)
        KEEP = re.compile(r'spsDrawerOpen|TRACKING|kgs-open|kgs-hide|aria-expanded|disabled')
        def keep(sel):
            L = b22.split(sel); R = [g.evaluate(b22.TEST, L) for g in pages]; e = [r for x in R for r in x if isinstance(r, str)]; assert not e, e[:3]
            return ','.join(x for x, *h in zip(L, *R) if any(h) or KEEP.search(x))
        out = []; tot = 0
        for h, d in b22.blocks(css):
            if h.startswith(('@media', '@supports')):
                q = [(keep(a), c) for a, c in b22.blocks(d)]; tot += len(q); q = [f'{a}{{{c.strip()}}}' for a, c in q if a]
                if q: out.append(h + '{\n' + '\n'.join(q) + '\n}')
            elif h.startswith('@'): out.append(f'{h}{{{d}}}'); print('そのまま', h)
            else:
                a = keep(h); tot += 1
                if a: out.append(f'{a}{{{d.strip()}}}')
        if 'TRACKING' not in css: out.append(open('../sp_20261215_service/n_add.css', encoding='utf-8').read()[:1500]); print('TRACKING の指定を足す必要あり')
        out.append('@media (min-width:769px){\nhtml #Journal .free.kgs{display:none!important}\n}\n@media (max-width:768px){\nhtml #Journal .kgp-pc{display:none!important}\n}')
        css2 = '\n'.join(out); b.close()
    s.kill()
    x = f'<!-- kg-service 31 2026-12-23 start -->\n<style>\n{css2}\n</style>\n{JS}<!-- kg-service 31 2026-12-23 end -->\n<div class="kgp-pc">\n' + open('before_31.txt', encoding='utf-8').read().strip() + '\n</div>\n' + body
    assert 'vercel' not in x, re.findall('.{40}vercel.{40}', x); assert 'TRACKING' in css2 and '¥' not in x
    open('body_31_full.txt', 'w', encoding='utf-8').write(x); print('規則', tot, '→', css2.count('{'), 'CSS', len(css2), 'スマホ本文', len(body), '全体', len(x))
