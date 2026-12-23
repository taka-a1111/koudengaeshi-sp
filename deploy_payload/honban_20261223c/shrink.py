# 本文を25,000字に収めるため、このページのスマホ表示で使わない指定と、外しても計算結果が変わらない指定を機械で除く（../honban_20261223b/shrink.py と同じ方法）。結果は shrunk.json
import re, os, json
from rehearse import live, UA, B, INV, px
from build import b22
from playwright.sync_api import sync_playwright
SHORT = len(__import__('sys').argv) > 1   # 引数 short：手で書いた aisatsu_sp.css から、要らない指定を同じ方法で除く
full = open('body_31.txt' if SHORT else 'body_31_full.txt', encoding='utf-8').read(); css = re.search(r'<style>(.*?)</style>', full, re.S)[1]
def decls(d):
    o = ['']; k = 0; s = None
    for c in d:
        if s: s = None if c == s else s
        elif c in '"\'': s = c
        elif c == '(': k += 1
        elif c == ')': k -= 1
        if c == ';' and not s and not k: o.append('')
        else: o[-1] += c
    return [x.strip() for x in o if x.strip()]
rules = []
for h, d in b22.blocks(css):
    if h.startswith('@media') and 'max-width:768' in h: rules += [[s, decls(c)] for s, c in b22.blocks(d)]
    elif h.startswith('@'): print('除いた', h)
    else: rules.append([h, decls(d)])
rules = [r for r in rules if r[0] != 'html #Journal .kgp-pc' and r[0] != '.kgp-pc']
OPT = r'''(R)=>{   // R=[[selector,[decl]]]。window.__kg に sheet と状態を置く
 const st=document.createElement('style');document.head.appendChild(st);const sh=st.sheet;[...document.querySelectorAll('style')].filter(s=>s.textContent.includes('kg-service')||s.textContent.includes('.kgp-pc{display:none')).forEach(s=>s.remove());
 const mk=(s,d)=>s+'{'+d.join(';')+'}';R.forEach((r,i)=>{sh.insertRule(mk(r[0],r[1]),i)});st.sheet.insertRule('#Journal .kgp-pc{display:none}',R.length);
 const t=document.createElement('div');const L=d=>{t.style.cssText=d.replace(/!important/g,'');return [...t.style]};
 window.__kg={sh,R,mk,L,els(s){const m=s.match(/::(before|after)/);const b=s.replace(/::[a-z-]+(\([^)]*\))?/g,'').replace(/:(hover|active|focus-visible|focus|visited)\b/g,'');try{return [[...document.querySelectorAll(b)],m?m[0]:null]}catch(e){return [[],null,1]}},
  read(E,p,P){let o='';for(const e of E){const s=getComputedStyle(e,p);for(const k of P)o+=s.getPropertyValue(k)+'|'}return o}};return true}'''
TRY = r'''([i,j])=>{const K=window.__kg,[s,d]=K.R[i];const P=K.L(d[j]);if(!P.length)return false;const parts=K.split(s);let S=parts.map(x=>K.els(x));const a=S.map(([E,p])=>K.read(E,p,P)).join('#');
 const nd=d.filter((_,k)=>k!==j);K.sh.deleteRule(i);K.sh.insertRule(K.mk(s,nd),i);const b=S.map(([E,p])=>K.read(E,p,P)).join('#');K.sh.deleteRule(i);K.sh.insertRule(K.mk(s,d),i);return a===b}'''
DROP = r'''([i,j])=>{const K=window.__kg,r=K.R[i];r[1].splice(j,1);K.sh.deleteRule(i);K.sh.insertRule(K.mk(r[0],r[1]),i)}'''
SPLIT = r'''window.__kg.split=s=>{const o=[''];let d=0;for(const c of s){if('(['.includes(c))d++;if(')]'.includes(c))d--;if(c===','&&!d)o.push('');else o[o.length-1]+=c}return o.map(x=>x.trim())};true'''
if __name__ == '__main__':
    old = live(31)
    if 'kg-service 31' in old: old = open('/tmp/p31.html', encoding='utf-8').read()
    i = old.index('<div class="journal-cont">') + 26; j = old.index('<div class="state_r">', i); j = old.rindex('</div>', i, j); html = old[:i] + '\n      <p> ' + full.strip() + ' </p>\n    ' + old[j:]
    with sync_playwright() as p:
        b = p.chromium.launch(proxy={'server': os.environ['HTTPS_PROXY']}, args=['--ignore-certificate-errors'])
        def op(w, o):
            c = b.new_context(viewport={'width': w, 'height': 900}, is_mobile=True, has_touch=True, ignore_https_errors=True, user_agent=UA); g = c.new_page()
            c.route('**/*', lambda r: r.abort() if any(k in r.request.url.replace('ajax.googleapis', '') for k in ('google', 'yimg', 'yahoo', 'ec-optimizer')) else r.continue_()); c.route('**/TRACKING/**', lambda r: r.fulfill(status=200, content_type='image/gif', body=px))
            c.route(re.compile(r'/pic-labo/kg_(aisatsu|housho|washi)'), lambda r: r.fulfill(path='../../sp/img/' + INV[r.request.url.split('/')[-1].split('?')[0]]))
            u = B % 31 + f'?shr={w}{o}'; c.route(u, lambda r: r.fulfill(status=200, headers={'content-type': 'text/html; charset=UTF-8'}, body=html)); g.goto(u, wait_until='domcontentloaded', timeout=90000); g.wait_for_timeout(3000)
            g.add_style_tag(content='*,*::before,*::after{transition:none!important;animation:none!important}')
            if o: g.evaluate("document.querySelectorAll('.free.kgs dt,.free.kgs li button').forEach(e=>e.click())"); g.evaluate("document.querySelector('.kgs-track,.k-tr').scrollTo(9999,0)"); g.wait_for_timeout(500)
            return g
        G = [op(w, o) for w, o in ((390, 0), (336, 0), (320, 1), (360, 1), (412, 0), (504, 1), (600, 0), (768, 1))]
        for g in G: g.evaluate(OPT, rules); g.evaluate(SPLIT)
        n0 = sum(len(d) for _, d in rules); keep = []; T = 's=>{const [E,p,x]=window.__kg.els(s);return x?-1:E.length}'
        for i in range(len(rules)):
            L = G[0].evaluate('s=>window.__kg.split(s)', rules[i][0]); keep.append([x for x in L if 'TRACKING' in x or 'spsDrawer' in x or any(g.evaluate(T, x) for g in (G[0], G[3]))])
        print('規則', len(rules), '→', sum(1 for k in keep if k))
        for i in range(len(rules) - 1, -1, -1):
            s, d = rules[i]
            if not keep[i] or re.search(r':(active|hover|focus)', s) or 'spsDrawer' in s or 'kg-sub' in s or 'TRACKING' in s or '.k-tg' in s or '.k-nav' in s: continue
            for j in range(len(d) - 1, -1, -1):
                if d[j].startswith('--'): continue
                if all(g.evaluate(TRY, [i, j]) for g in G):
                    for g in G: g.evaluate(DROP, [i, j])
                    d.pop(j)
        # !important を外しても変わらないものは外す
        IMP = r'''([i,j])=>{const K=window.__kg,[s,d]=K.R[i];const P=K.L(d[j]);if(!P.length)return false;const S=K.split(s).map(x=>K.els(x));const rd=()=>S.map(([E,p])=>K.read(E,p,P)).join('#');const a=rd();const nd=d.map((x,k)=>k===j?x.replace('!important',''):x);K.sh.deleteRule(i);K.sh.insertRule(K.mk(s,nd),i);const b=rd();K.sh.deleteRule(i);K.sh.insertRule(K.mk(s,d),i);return a===b}'''
        SETI = r'''([i,j])=>{const K=window.__kg,r=K.R[i];r[1][j]=r[1][j].replace('!important','');K.sh.deleteRule(i);K.sh.insertRule(K.mk(r[0],r[1]),i)}'''
        for i in range(len(rules)):
            s, d = rules[i]
            if not SHORT or not keep[i] or 'spsDrawer' in s or 'kg-sub' in s or 'TRACKING' in s: continue
            for j in range(len(d)):
                if '!important' in d[j] and all(g.evaluate(IMP, [i, j]) for g in G):
                    for g in G: g.evaluate(SETI, [i, j])
                    d[j] = d[j].replace('!important', '')
        out = [[','.join(k), d] for k, (s, d) in zip(keep, rules) if k and d]; print('指定', n0, '→', sum(len(d) for _, d in out)); b.close()
    json.dump(out, open('shrunk2.json' if SHORT else 'shrunk.json', 'w'), ensure_ascii=False, indent=0); print('字数', sum(len(s) + len(';'.join(d)) + 3 for s, d in out))
    print('\n'.join(f'{s}{{{";".join(d)}}}' for s, d in out))
