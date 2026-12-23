# 本番に入れる body_31.txt を作る（本文は25,000字まで）。PC用は今の本文（before_31.txt）、スマホ用は sp_31.html を sp_31.js がPC用の本文の見出し・画像も使って組み立てる
# 使い方：python3 shorten.py → compare.py で body_31_full.txt と1画素ずつ比べる
import re, hashlib, subprocess
H = 'https://koudengaesi-e-shop.net/'
rd = lambda f: open(f, encoding='utf-8').read()
pc = re.sub(r'<!--.*?-->', '', rd('before_31.txt'), flags=re.S).replace('"' + H, '"/').replace(' />', '>').replace('\t', '')
pc = re.sub(r'<a name="([^"]*)" id="\1">', r'<a id="\1">', pc)      # 同じ名前の id と name は id だけにする（飛び先は同じ）
pc = re.sub(r'\s*\n\s*', '\n', pc).strip()
pc = re.sub(r'(<br>)\n', r'\1', pc)
uq = lambda t: re.sub(r'<[a-z][^<>]*>', lambda m: re.sub(r'="([\w./:#%-]+)"(?=[\s>])', r'=\1', m[0]), t)   # 空白などのない属性値の引用符は省ける
B = r'(?:h\d|p|div|ul|li)\b'; pc = re.sub(r'\n(?=</?%s)' % B, '', pc); pc = re.sub(r'(</?%s[^>]*>)\n' % B, r'\1', pc)   # ブロックの前後の改行は表示に関係しない
pc = uq(pc).replace('</li>', '').replace('style="clear: both;"', 'style=clear:both')
css = re.sub(r'\s*\n', '\n', rd('aisatsu_sp.css')).strip()
js = re.sub(r'/\*.*?\*/\n?', '', rd('sp_31.js')).strip()
sp = re.sub(r'>\n<', '><', rd('sp_31.html')).strip()
sp = re.sub(r'</(?:td|tr|th|dt|dd|p)>(?=<(?:td|tr|th|dt|dd|p|/dl|/table|/div|/dd)\b)', '', sp)   # 省略できる閉じタグ
sp = uq(sp)
css = re.sub(r'\n', '', css); js = re.sub(r'(?<=[,;{}])\n', '', js); pc = pc.replace('style="margin-bottom: 10px;"', 'style=margin-bottom:10px')
# スマホ用のクラス名（k-…）は2文字に短くする。元の名前は aisatsu_sp.css・sp_31.html・sp_31.js を見る
names = sorted({*re.findall(r'\bk-[a-z0-9]+', css + sp + js)} - {'k-0', 'k-1'}, key=lambda n: (-len(n), n))
short = {n: 'k' + 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'[i] for i, n in enumerate(n for n in names if not re.fullmatch(r'k-\d', n))}
ren = lambda t: re.sub(r'\bk-[a-z][a-z0-9]*', lambda m: short[m[0]], t)
css, sp, js = ren(css), ren(sp), ren(js)
x = f'<!-- kg-service 31 2026-12-23 -->\n<style>\n{css}\n</style>\n<div class="kgp-pc">\n{pc}\n</div>\n{sp}\n<script>\n{js}\n</script>\n'
x = ''.join(c if ord(c) < 128 or c.encode('euc_jp', 'ignore') else '&#%d;' % ord(c) for c in x); assert 'vercel' not in x and '¥' not in x
open('body_31.txt', 'w', encoding='utf-8').write(x); print('文字数', len(x), '改行を2字と数えると', len(x) + x.count('\n'), dict(css=len(css), js=len(js), pc=len(pc), sp=len(sp)), hashlib.sha256(x.encode()).hexdigest()[:16])
