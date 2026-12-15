(function(){try{
 if(!document.documentElement.classList.contains('kg-free'))return;
 document.addEventListener('DOMContentLoaded',function(){
  /* ページ名の全角スペースで2行に分ける（スマホのみ） */
  if(!window.matchMedia('(max-width:768px)').matches)return;
  /* 目次の小項目を開け閉めする（JSが動かないときは全部出たまま） */
  var ls=[].slice.call(document.querySelectorAll('#Journal .kgs #menu_left li')),cur=null,g=[];
  ls.forEach(function(li){if(li.classList.contains('kgs-l1')){cur={p:li,c:[]};g.push(cur);}else if(cur){cur.c.push(li);}});
  g.forEach(function(x){if(!x.c.length||x.p.querySelector('.kgs-tg'))return;
   var b=document.createElement('button');b.type='button';b.className='kgs-tg';
   function set(o){b.setAttribute('aria-label',o?'小項目を閉じる':'小項目を開く');b.setAttribute('aria-expanded',o?'true':'false');x.c.forEach(function(l){l.classList.toggle('kgs-hide',!o);});}
   x.p.classList.add('kgs-has');x.p.appendChild(b);set(false);b.addEventListener('click',function(){set(b.getAttribute('aria-expanded')!=='true');});});
  var a=document.querySelector('#Journal article>h2 a');if(!a||a.querySelector('.kgs-t1'))return;
  var t=a.textContent.trim().split('　');if(t.length!==2)return;
  a.textContent='';
  ['kgs-t1','kgs-t2'].forEach(function(c,i){var s=document.createElement('span');s.className=c;s.textContent=t[i];a.appendChild(s);});
 });
}catch(e){}})();
