import re,difflib
from bs4 import BeautifulSoup,Comment
def txt(f,fix=None):
    h=open(f,encoding='utf-8').read()
    i=h.index('<div class="journal-cont">'); h=h[i:h.index('<div class="state_r">',i)]
    h=h.replace('<b行数の変更を伴わない修正前後各5文字以内の修正は無料で対応可能< b="">','行数の変更を伴わない修正前後各5文字以内の修正は無料で対応可能')
    if f.startswith('e'): 
        print('  元の該当箇所:',re.search(r'カードタイプの挨拶状は.{0,90}',h,re.S)[0][:110].replace('\n',' ') if 'aisatsu1' in h else '')
        h=re.sub(r'<b(行数の変更[^<]*?無料で対応可能)<[^>]*>',r'\1',h)
    s=BeautifulSoup(h,'html.parser')
    for c in s.find_all(string=lambda x:isinstance(x,Comment)): c.extract()
    for x in s.select('table'): x.extract()
    ids={a.get('id') or a.get('name') for a in s.select('a[id],a[name]')}
    im=sorted(x['src'].strip().split('/')[-1] for x in s.select('img')); ln=sorted(re.sub(r'\s','',a['href']).split('/')[-1] for a in s.select('a[href]'))
    return re.sub(r'\s|　','',s.get_text()),ids,im,ln
for a,b in (('e31.html','aisatsu2.html'),('e29.html','noshi2.html')):
    x,y=txt(a),txt(b); print(a,len(x[0]),b,len(y[0]))
    for o in difflib.SequenceMatcher(None,x[0],y[0],autojunk=False).get_opcodes():
        if o[0]!='equal': print('  ',o[0],repr(x[0][o[1]:o[2]]),'->',repr(y[0][o[3]:o[4]]),'| 前:',x[0][max(0,o[1]-12):o[1]])
    print('  なくなったアンカー',x[1]-y[1],'なくなった画像',set(x[2])-set(y[2]),'なくなったリンク',set(x[3])-set(y[3]),'増えたリンク',set(y[3])-set(x[3]))
    print('  飛び先なし',[l for l in y[3] if l.startswith('#') and len(l)>1 and l[1:] not in y[1]])
