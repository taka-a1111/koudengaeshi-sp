# 動きの点検：目次の飛び先・「目次へ」・#付きURL（ほかのページのMENUから来るもの）・ボタンのリンク先・ページ名。使い方：python3 act.py reh|live
from rehearse import *
MODE = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
    H = splice(live(8), 8) if MODE == 'reh' else None
    TOP = "i=>{const e=document.getElementById(i);return [Math.round(e.getBoundingClientRect().top),!!e.closest('#kg')]}"
    def op(w, tag=''):
        c = b.new_context(viewport={'width': w, 'height': 800}, is_mobile=w < 769, has_touch=w < 769, ignore_https_errors=True, **({'user_agent': UA} if w < 769 else {})); g = c.new_page(); g.er = []; g.on('pageerror', lambda e: g.er.append(str(e)[:90]))
        c.route('**/*', lambda r: r.abort() if any(s in r.request.url.replace('ajax.googleapis', '') for s in ('google', 'yimg', 'yahoo', 'TRACKING', 'ec-optimizer')) else r.continue_()); u = B % 8 + f'?act={time.time()}'
        if H: c.route(re.compile(re.escape(u)), lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=H))
        g.goto(u + tag, wait_until='load', timeout=90000); g.wait_for_timeout(2500); return g
    for w in (336, 390):
        for t in ('cart', 'excel', 'fax', 'tel', 'eraberu2'): g = op(w, '#' + t); print(w, '#' + t, g.evaluate(TOP, t), g.er); g.context.close()
        g = op(w); o = []
        for t in ('cart', 'excel', 'fax', 'tel'):
            g.click(f'#kg #menu_left a[href="#{t}"]'); g.wait_for_timeout(700); a = g.evaluate(TOP, t)[0]; g.locator('#kg .kgs-up a').nth(len(o)).click(); g.wait_for_timeout(700); o.append((a, g.evaluate(TOP, 'kgs-top')[0]))
        print(w, '目次→見出し・「目次へ」→目次', o, 'ページ名', g.evaluate("document.querySelector('#Journal article>h2').innerText.trim()"), 'リンク', g.evaluate("[...document.querySelectorAll('#kg a[href]')].map(a=>a.getAttribute('href')).filter(h=>h[0]!='#')"))
        print(w, '色', g.evaluate("(()=>{const s=(q,p,k)=>getComputedStyle(document.querySelector('#kg '+q),p)[k];return {チェック:s('.kgs-check li','::before','borderRightColor'),メール:s('.kgl-ct>a',null,'color'),目次へ:s('.kgs-up a',null,'color'),枠:s('.kgs-up a',null,'borderTopColor'),印:s('.kgs-up a','::before','borderTopColor'),見出し:s('h3',null,'backgroundColor'),番号:s('.kgl-st i',null,'backgroundColor')}})()"), g.er); g.context.close()
    for t in ('excel', 'eraberu3'): g = op(1280, '#' + t); print(1280, '#' + t, g.evaluate("i=>{const e=document.querySelector('.kgp-pc [name='+i+']')||document.querySelector('.kgp-pc #'+i);return Math.round(e.getBoundingClientRect().top)}", t), 'ページ名', g.evaluate("document.querySelector('#Journal article>h2').innerText.trim()"), g.er); g.context.close()
    b.close()
