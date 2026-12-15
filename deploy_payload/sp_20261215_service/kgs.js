(function(){try{
 if(!document.documentElement.classList.contains('kg-free'))return;
 document.addEventListener('DOMContentLoaded',function(){
  /* ページ名の全角スペースで2行に分ける（スマホのみ） */
  if(!window.matchMedia('(max-width:768px)').matches)return;
  var a=document.querySelector('#Journal article>h2 a');if(!a||a.querySelector('.kgs-t1'))return;
  var t=a.textContent.trim().split('　');if(t.length!==2)return;
  a.textContent='';
  ['kgs-t1','kgs-t2'].forEach(function(c,i){var s=document.createElement('span');s.className=c;s.textContent=t[i];a.appendChild(s);});
 });
}catch(e){}})();
