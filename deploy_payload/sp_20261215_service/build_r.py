# 先方の 2026-12-23 20:15 の指示を反映した見本（build_r.py）。chumon9（8）＝ chumon8 の、チェックの印・「目次へ」・メールアドレスのリンクだけを紫に戻す（色は chumon7 と同じ）
# 使い方：python3 build_r.py（r_add.css はこのページだけに足す。kgs.css には入れない）
import re
from build_l import D, SP
BUILD = 'kgs-sample 2026-12-23 design-r'
if __name__ == '__main__':
    rd = lambda p: open(p, encoding='utf-8').read()
    t = rd(f'{SP}/chumon8.html'); s = t.index('<!-- kg-service start -->'); e = t.index('</style>', s); assert e < t.index('<!-- kg-service end -->')
    t = t[:e] + rd(f'{D}/r_add.css') + t[e:]; t, k = re.subn(r'<!-- BUILD: [^>]*-->', f'<!-- BUILD: {BUILD} chumon9 -->', t, count=1); assert k == 1
    open(f'{SP}/chumon9.html', 'w', encoding='utf-8').write(t); print('chumon9')
