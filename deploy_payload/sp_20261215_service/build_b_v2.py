import re, sys
import build as B
from build import HOST, UP, fig
BUILD='kgs-sample 2026-12-16 pay2'
def h3(i,t): return f'<a name="{i}" id="{i}"></a>\n<h3 class="title_c">{t}</h3>\n'
def h4(t): return f'<h4 class="kgs-h4">{t}</h4>\n'
def frame(*x): return '<div class="kgs-frame">'+''.join(f'<span>{y}</span>' for y in x)+'</div>\n'
def steps(xs): return '<ol class="kgs-steps">\n'+''.join(f'<li><i class="kgs-n">{n}<s>．</s></i>{x}</li>\n' for n,x in zip('１２３４５６７',xs))+'</ol>\n'
I='/image/payment/'
def flow(big,small,alt,xs):
    return f'<div class="kgs-pconly"><a href="{I+big}" target="_blank"><img alt="{alt}" src="{I+small}" border="0"></a></div>\n<div class="kgs-sponly" style="display:none">\n'+steps([f'<b>{a}</b>'+''.join(f'<span>{y}</span>' for y in b) for a,b in xs])+'</div>\n'
rows=[('manner1','銀行振込',0),('manner3','クレジットカード決済',0),('manner4','コンビニ(番号端末式)・銀行ATM・ネットバンキング決済',0),('manner5','エクセル・FAX・お電話でご注文の場合',0),('manner6','領収書の発行について',0)]
P='<div id="menuwrap" class="kgs-pay">\n<div id="menumokuji"><span class="kgs-pconly">目次</span><span class="kgs-sponly" style="display:none">お支払い方法の一覧</span></div>\n<div id="menu_left">\n<ul>\n'+''.join(f'<li class="kgs-l1 kgs-solo{" kgs-last" if i==4 else ""}"><a href="#{a}"><span class="kgs-no"></span><span class="kgs-lb">{t}</span></a></li>\n' for i,(a,t,h) in enumerate(rows))+'</ul>\n</div>\n<div style="clear: both;"></div>\n</div>\n'
P+=h3('manner1','銀行振込')+'<p>ご注文後のメールに記載しております銀行口座へお振り込みください。</p>\n'+frame('※<b>振込手数料は、お客様でご負担</b>くださいますようお願いいたします。')
P+='<a name="manner2" id="manner2"></a>\n<p>銀行振込でお支払いのお客様へ朗報！キャッシュバックキャンペーンを実施中です。</p>\n<div class="kgs-mid"><a title="キャッシュバックキャンペーン！！" href="/hpgen/HPB/entries/7.html#Refund2"><img alt="キャッシュバックキャンペーン！！" src="/image/payment/btn01.gif" border="0"></a></div>\n'+UP
P+=h3('manner3','クレジットカード決済')+'<p>ご利用可能なクレジットカードは、VISA、MASTER、UFJ、NICOS、DC、JCB, AMEX、DINERSです。</p>\n<div class="kgs-mid"><img alt="クレジットカード" src="/image/payment/card_img.gif" border="0"></div>\n<p>分割払い・リボ払いもご利用可能となっております。</p>\n'
P+=frame('お客さまに安心してご利用いただくために、クレジットカード番号の入力画面では暗号化（SSL）を行っており、高いセキュリティを保っております。安心してご利用ください。')+'<div class="kgs-mid"><a href="https://cart.shopserve.jp/anshin/index.html"><img alt="あんしんクレジットカード決済システム" src="https://cart.shopserve.jp/anshin/bnr_anshin235.gif" width="235" height="80" border="0"></a></div>\n'+UP
P+=h3('manner4','<span class="kgs-nb">コンビニ(番号端末式)</span>・<span class="kgs-nb">銀行ATM</span>・<span class="kgs-nb">ネットバンキング決済</span>')+'<p>ご注文完了後、「お支払い番号」が完了画面、もしくは注文後の確認メールに表示されます。</p>\n<p>以下のいずれかの場所で「お支払い番号」を入力し、お支払いください。<br>コンビニの専用端末、銀行ATM、ネットバンク、いずれもご利用いただけます。</p>\n'+frame('<b>注文日を含む６日以内</b>にお支払いください。','ご入金を確認次第、商品の発送手続きを開始いたします。')
P+=fig(I+'shiharaiichiran_cart.gif',I+'shiharaiichiran_cart.gif','コンビニ(番号端末式)・銀行ATM・ネットバンキング決済')+'<ul class="kgs-list kgs-sponly" style="display:none">\n<li><i class="kgs-m">◇</i>コンビニの専用端末でのお支払いについて、<span class="kgs-nb">30万円以上</span>は銀行ATM、ネットバンクをご利用ください。</li>\n<li><i class="kgs-m">◇</i>セブンイレブンはご利用いただけません。</li>\n</ul>\n'+'<p><b>※お支払いの流れについては<a href="//cart6.shopserve.jp/shiharai/index.html">こちら</a>をご覧ください。</b></p>\n'
M=('注文後に届くメールをご確認いただきます。',['ご購入者の注文完了画面、またはご注文後の確認メールに記載されているURLをクリックして開きます。'])
P+=h4('【コンビニの専用端末の場合】')+flow('cvsbank_flow02-b.jpg','cvsbank_flow02.jpg','コンビニの専用端末の場合の流れ',[M,
 ('支払うコンビニを選択いただきます。',['購入者がURLをクリックすると、お支払い場所を選択する画面が表示されます。','「ローソン・ファミリーマートでのお支払い」、「サークルKサンクスでのお支払い」、「ミニストップ・デイリーヤマザキ・スリーエフでのお支払い」のいずれかを選択します。']),
 ('ページ内で番号を確認いただきます。',['購入者が選択した画面で表示される「お客様番号」と「確認番号」を確認します。','※「お客様番号」と「確認番号」はすべての支払先で共通なので、発番後に支払いを変更しても問題有りません。']),
 ('コンビニで支払いいただきます。',['購入者がコンビニ各店舗にてお支払いします。','コンビニの端末で「お客様番号」と「確認番号」を入力して、申込券を発券し、レジにて支払います。'])])
P+=h4('【銀行ATMの場合】')+flow('cvsbank_flow07-b.jpg','cvsbank_flow07.jpg','銀行ATMの場合の流れ',[M,
 ('支払方法を「ATM（ペイジー）でお支払」を選択の上、ページ内で番号を確認します。',['購入者がURLをクリックすると、お支払い場所を選択する画面が表示されます。','「ATM（ペイジー）でのお支払」を選択します。','購入者が選択した画面で表示される「収納機関番号」、「お客様番号」、「確認番号」を確認します。','「収納機関番号」、「お客様番号」、「確認番号」は全ての支払い先で共通なので、発番後に支払い先を変更しても問題ありません。']),
 ('購入者がＡＴＭでお支払をします。',['各銀行ATMの「税金・料金払込」を選択し、「収納機関番号」、「お客様番号」、「確認番号」を入力し、お支払いします。'])])
P+=h4('【ネットバンキングの場合】')+flow('cvsbank_flow09-b.jpg','cvsbank_flow09.jpg','ネットバンキングの場合の流れ',[M,
 ('支払うネットバンクを選択します。',['購入者がURLをクリックすると、お支払場所を選択する画面が表示されます。','「ネットバンキング（ペイジー）」でのお支払い、または「じぶん銀行・ジャパンネット銀行・住信SBIネット銀行・楽天銀行」を選択します。','300行以上の銀行の中からご選択いただきます。']),
 ('ネットバンク側のページで入金します。',['購入者が選択したネットバンク側の画面に移ります。','※「ネットバンキング（ペイジー）」の中のネットバンクを選択された場合、別ウィンドウがもう一つ立ち上がります。','ネットバンク側の画面で入金作業をおこないます。'])])+UP
P+=h3('manner5','<span class="kgs-nb">エクセル・FAX・お電話で</span>ご注文の場合')+'<p>エクセル・FAX・お電話でのご注文の場合は、当店にてご注文内容を確認後、翌営業日までにメールでご注文商品や合計金額、ご決済方法等をご案内いたします。</p>\n<p>ご注文いただきましたら、当店からお送りしますご案内メールをお待ちください。</p>\n'+UP
P+=h3('manner6','領収書の発行について')+'<p>領収書の発行は、お支払方法により、以下の通りとさせていただきます。</p>\n'
for a,b in (('１．銀行振込','金融機関が発行する振込依頼書、払込受領書、入出金明細書、取引明細書等をもって領収書に代えさせていただきます。'),('２．クレジットカード決済','クレジットカード会社が発行する利用明細書をもって領収書に代えさせていただきます。'),('３．コンビニ決済、ネットバンク決済、電子マネー決済','コンビニの店頭レジ・専用端末にて発行されるレシート、領収書、取引明細書等をもって領収書に代えさせていただきます。')):
    P+=f'<h4 class="tuiki2"><b>{a}</b></h4>\n<p>{b}</p>\n'
P+=frame('※当店からの領収書発行をご希望の場合は、電子データ（PDFファイル）をメールでお送りいたします。ご注文フォームの通信欄か備考欄にその旨をご記入ください。','※紙による領収書の発行は行っておりませんので予めご了承ください。')
P+=h4('▼コンビニでの領収書の印刷方法'.replace('▼',''))+'<p>PDFファイルの領収書は以下のようにコンビニで印刷が可能です。<br>以下の例は、セブンイレブンです。</p>\n<p><a href="https://www.printing.ne.jp/support/lite/index.html">ネットプリント</a></p>\n<p>上記のURLより、以下のような手順で進めてください。<br>予約番号が発行されましたら、その番号を持ってセブンイレブンで印刷してください。</p>\n'
P+=steps(['今すぐファイル登録','利用を開始する','普通紙にプリント','ファイルをアップロード','登録する','予約番号を控える','コンビニでプリント'])+'<p>なお、他のコンビニでも同様の手順でプリントが可能です。<br><a href="https://networkprint.ne.jp/Lite/start?lang=jajp">ファミリーマート・ローソンのネットワークプリントサービス</a></p>\n'+UP
P='<div class="free kgs kgs-payb">\n'+P+'</div>\n'
BAD=re.compile(r'gtag|TRACKING/tracking\.php|googletagmanager|google-analytics|_gaq|ytag|yjDataLayer|s\.yimg\.jp|ec-optimizer|ExpSc|ExpSid|estore_beacon|esShopKey|ie7-js',re.I)
def page(src,out,cls,body=None,css='',js='',extra=''):
    t=open(src,encoding='utf-8').read().replace('\r\n','\n')
    for tag in('script','noscript'): t=re.sub(r'<%s\b[^>]*>.*?</%s>'%(tag,tag),lambda m:'' if BAD.search(m[0]) else m[0],t,flags=re.S|re.I)
    if body:
        s=t.index('<div class="journal-cont">')+len('<div class="journal-cont">'); e=t.index('<div class="state_r">'); t=t[:s]+'\n'+body+'</div>\n\n    '+t[e:]
    t=re.sub(r'(\b(?:src|href|action|data-src|poster)\s*=\s*["\'])\s*(/(?!/)[^"\']*)',lambda m:m[1]+HOST+m[2],t)
    t=re.sub(r'url\((["\']?)(/(?!/)[^)"\']*)',lambda m:f'url({m[1]}{HOST}{m[2]}',t)
    t=t.replace('src="img/logo.jpg"',f'src="{HOST}/SHOP/img/logo.jpg"')
    head=f'<!-- BUILD: {BUILD} -->\n<meta name="robots" content="noindex,nofollow">\n<script>window.dataLayer=[];window.gtag=function(){{}};window.ytag=function(){{}};window.yjDataLayer=[];window.ga=function(){{}};document.documentElement.classList.add({cls});</script>\n'
    t=t.replace('<head>','<head>\n'+head,1); i=t.index('</head>')
    t=t[:i]+'<!-- kg-service start -->\n<style>\n'+css+'</style>\n<script>\n'+js+'</script>\n<!-- kg-service end -->\n'+extra+t[i:]
    open(out,'w',encoding='utf-8').write(t); print(out,len(t),'残り',re.findall(r'gtag/js|google-analytics|ytag\.js|beacon|ec-optimizer',t))
# 見本だけ：並び順・ページ送りは動かさない（本番のページへ飛ばないように）
STOP='''<script>document.addEventListener('DOMContentLoaded',function(){function n(){var d=document.createElement('div');d.textContent='見本のため、ページ送りと並び順は動きません';d.style.cssText='position:fixed;left:16px;right:16px;bottom:90px;z-index:99999;padding:14px;background:#333;color:#fff;font-size:15px;text-align:center';document.body.appendChild(d);setTimeout(function(){d.remove()},2200);}
var f=document.forms.REVIEWLIST;if(f){f.submit=n;window.changePage=n;}window.estoreReview=function(){};});</script>
'''
if __name__=='__main__':
    for x in ('div','ol','li','a','h3','h4','p','span','b','i'): assert len(re.findall(r'<%s\b'%x,P))==len(re.findall(r'</%s>'%x,P)),x
    rd=lambda f:open('src/'+f,encoding='utf-8').read()
    if len(sys.argv)>1: page('e3.html','oshiharai2.html','"kg-sub","kg-free"',P,rd('kgs.css'),rd('kgs.js'))
    else: page('erl.html','koe2.html','"kg-sub","kg-rev"',None,rd('kgr.css'),rd('kgr.js'),STOP)
    open('src/body_entries3.html','w',encoding='utf-8').write(P)
