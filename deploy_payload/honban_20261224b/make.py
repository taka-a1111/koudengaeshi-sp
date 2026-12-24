# 公開中の本文（entries/2・8・29・31・206）に、一覧ページ（categories/1242・1250）で開かれたときだけ、足したデザインとスマホ用の本文を外して元の本文に戻す指定を足す
# 各ページ（#Journal がある）では何も変わらない。使い方：python3 make.py → body_N.txt
import hashlib
SRC = {2: '../honban_20261224/body_2.txt', 206: '../honban_20261224/body_206.txt', 8: '../honban_20261223e/body_8.txt', 29: '../honban_20261223b/body_29.txt', 31: '../honban_20261223c/body_31.txt'}
OFF = "<script>if(!document.getElementById('Journal'))document.querySelectorAll('article style,.kgp-pc~.kgs').forEach(function(e){e.remove()})</script>\n"
def one(t, a, b): assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, b)
def add(n, t):
    if n in (2, 8): return one(t, f'<!-- kg-service {n} ' + ('2026-12-24' if n == 2 else '2026-12-23') + ' end -->', OFF + f'<!-- kg-service {n} ' + ('2026-12-24' if n == 2 else '2026-12-23') + ' end -->')
    if n == 29: return one(t, "q('.kgp-pc a[id],.kgp-pc a[name]'", "q('#Journal .kgp-pc a[id],#Journal .kgp-pc a[name]'").rstrip() + '\n' + OFF
    if n == 31:   # 本文がほぼ上限なので、いまの script の中に入れる
        t = one(t, "{const d=document,P=d.querySelector('.kgp-pc')", "{const d=document;if(d.getElementById('Journal')){const P=d.querySelector('.kgp-pc')")
        i = t.rindex('</script>'); assert t[:i].endswith('})}\n') and not t[i + 9:].strip()
        return t[:i - 2] + "}else d.querySelectorAll('article style,.kgp-pc~#kg').forEach(e=>e.remove())}\n" + t[i:]
    if n == 206: return one(one(t, "if(!K||!matchMedia(", "if(!K||!D.getElementById('Journal')||!matchMedia("), '<!-- kg-service 206 2026-12-24 end -->', OFF + '<!-- kg-service 206 2026-12-24 end -->')
if __name__ == '__main__':
    for n, f in SRC.items():
        s = open(f, encoding='utf-8').read(); t = add(n, s); assert len(t) < 25000, (n, len(t)); open(f'body_{n}.txt', 'w', encoding='utf-8').write(t); print(n, len(s), '→', len(t), hashlib.sha256(t.encode()).hexdigest()[:16])
