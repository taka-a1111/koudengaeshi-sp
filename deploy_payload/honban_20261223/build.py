# 公開済み2ページ（entries/60・232）の下部の空きを詰める。honban_20261222 の本文に指定を1かたまり足すだけ
import hashlib
OLD='html.kg-free #main-column:has(.kgs){display:flex;flex-direction:column}'
ADD='''
/* 12/23 アクセス計測の1pxの画像が縦並びの指定で画面幅に広がるのを止め、パンくずの下の空きも詰める */
html.kg-free #main-column:has(.kgs)>img[src*="/TRACKING/"]{position:absolute!important;width:1px!important;height:1px!important;margin:0!important}
html.kg-free #contents:has(.kgs){padding-bottom:0!important}'''
for n in (60,232):
    t=open(f'../honban_20261222/body_{n}.txt',encoding='utf-8').read(); assert t.count(OLD)==1
    u=t.replace(OLD,OLD+ADD); open(f'body_{n}.txt','w',encoding='utf-8').write(u)
    print(n,len(t),len(u),hashlib.sha256(t.encode()).hexdigest()[:16],hashlib.sha256(u.encode()).hexdigest())
