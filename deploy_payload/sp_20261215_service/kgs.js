(function(){try{
 if(!document.documentElement.classList.contains('kg-free'))return;
 document.addEventListener('DOMContentLoaded',function(){
  /* ページ名の全角スペースで2行に分ける（スマホのみ） */
  if(!window.matchMedia('(max-width:768px)').matches)return;
  /* PCとスマホで本文を分けているページ（注文方法など）は、スマホではPC側のアンカーを外し、ページ内リンクと#付きのURLがスマホ側へ飛ぶようにする */
  var pc=[].slice.call(document.querySelectorAll('#Journal .kgs>.kgs-pconly a[id],#Journal .kgs>.kgs-pconly a[name]'));
  if(pc.length){pc.forEach(function(x){x.removeAttribute('id');x.removeAttribute('name');});
   var hs=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));if(hs)setTimeout(function(){hs.scrollIntoView();},0);}
  /* よくあるご質問：質問（dt）を押すと答え（dd）が開く。JSが動かないときは全部開いたまま */
  [].forEach.call(document.querySelectorAll('#Journal .kgs-faq dl>dt'),function(dt,i){
   if(dt.querySelector('.kgs-tg'))return;
   var ds=[],n=dt.nextElementSibling;while(n&&n.tagName!=='DT'){if(n.tagName==='DD')ds.push(n);n=n.nextElementSibling;}
   if(!ds.length)return;
   /* 「Q」「A」の画像の後ろの全角スペースはスマホでは外す（画像の代わりに印を出すため） */
   [dt].concat(ds).forEach(function(e){var m=e.firstElementChild,x=(m&&m.tagName==='IMG'&&e.firstChild===m)?m.nextSibling:e.firstChild;if(x&&x.nodeType===3)x.nodeValue=x.nodeValue.replace(/^[\s\u3000]+/,'');});
   var b=document.createElement('button');b.type='button';b.className='kgs-tg';ds[0].id=ds[0].id||'kgs-faq'+i;b.setAttribute('aria-controls',ds[0].id);
   function set(o){b.setAttribute('aria-label',o?'答えを閉じる':'答えを開く');b.setAttribute('aria-expanded',o?'true':'false');dt.classList.toggle('kgs-open',o);ds.forEach(function(d){d.classList.toggle('kgs-hide',!o);});}
   dt.classList.add('kgs-q');dt.appendChild(b);set(false);
   dt.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('a'))return;set(b.getAttribute('aria-expanded')!=='true');});});
  /* 目次の小項目を開け閉めする（JSが動かないときは全部出たまま） */
  var ls=[].slice.call(document.querySelectorAll('#Journal .kgs #menu_left li')),cur=null,g=[];
  ls.forEach(function(li){if(li.classList.contains('kgs-l1')){cur={p:li,c:[]};g.push(cur);}else if(cur){cur.c.push(li);}});
  g.forEach(function(x){if(!x.c.length||x.p.querySelector('.kgs-tg'))return;
   var b=document.createElement('button');b.type='button';b.className='kgs-tg';
   function set(o){b.setAttribute('aria-label',o?'小項目を閉じる':'小項目を開く');b.setAttribute('aria-expanded',o?'true':'false');x.c.forEach(function(l){l.classList.toggle('kgs-hide',!o);});}
   x.p.classList.add('kgs-has');x.p.appendChild(b);set(false);b.addEventListener('click',function(){set(b.getAttribute('aria-expanded')!=='true');});});
  /* 見出しを押すと開く欄（6章の備考）。目次や #aisatsu23 から来たときは開く */
  [].forEach.call(document.querySelectorAll('#Journal .kgs-acc'),function(w,i){
   var h=w.querySelector('h3'),d=w.querySelector('.kgs-accb'),k=w.querySelector('a[id]');if(!h||!d||h.querySelector('.kgs-tg'))return;
   d.id=d.id||'kgs-accb'+i;var b=document.createElement('button');b.type='button';b.className='kgs-tg';b.setAttribute('aria-controls',d.id);
   function set(o){b.setAttribute('aria-label',o?'備考を閉じる':'備考を開く');b.setAttribute('aria-expanded',o?'true':'false');d.classList.toggle('kgs-hide',!o);}
   function go(){if(k&&location.hash==='#'+k.id)set(true);}
   w.classList.add('kgs-on');h.appendChild(b);set(false);go();window.addEventListener('hashchange',go);
   h.addEventListener('click',function(){set(b.getAttribute('aria-expanded')!=='true');});
   if(k)[].forEach.call(document.querySelectorAll('#Journal a[href="#'+k.id+'"]'),function(x){x.addEventListener('click',function(){set(true);});});});
  /* 写真と文の見本のスライド（JSが動かないときも指で送れる） */
  [].forEach.call(document.querySelectorAll('#Journal .kgs-slide'),function(w){
   var t=w.querySelector('.kgs-track'),n=t?t.children.length:0;if(n<2||w.querySelector('.kgs-nav'))return;
   var v=document.createElement('div'),c=document.createElement('span'),bs=[];v.className='kgs-nav';c.className='kgs-ct';
   function at(){return Math.max(0,Math.min(n-1,Math.round(t.scrollLeft/(t.clientWidth||1))));}
   function up(){var i=at();c.textContent=(i+1)+' / '+n;bs[0].disabled=i===0;bs[1].disabled=i===n-1;}
   ['前の画像','次の画像'].forEach(function(l,i){var b=document.createElement('button');b.type='button';b.className=i?'kgs-nx':'kgs-pv';b.setAttribute('aria-label',l);
    b.addEventListener('click',function(){t.scrollTo({left:(at()+(i?1:-1))*t.clientWidth,behavior:'smooth'});});bs.push(b);});
   v.appendChild(bs[0]);v.appendChild(c);v.appendChild(bs[1]);w.appendChild(v);up();
   var q;t.addEventListener('scroll',function(){clearTimeout(q);q=setTimeout(up,60);},{passive:true});});
  var a=document.querySelector('#Journal article>h2 a');if(!a||a.querySelector('.kgs-t1'))return;
  var t=a.textContent.trim().split('　');if(t.length!==2)return;
  a.textContent='';
  ['kgs-t1','kgs-t2'].forEach(function(c,i){var s=document.createElement('span');s.className=c;s.textContent=t[i];a.appendChild(s);});
 });
}catch(e){}})();
