/* お客様の声：クラスを付け、平均点・件数とページ送りを整える（スマホのみ） */
(function(){try{
 var h=document.documentElement;
 if(/^\/SHOP\/rating_list\d*\.html$/.test(location.pathname))h.classList.add('kg-rev');
 if(!h.classList.contains('kg-rev'))return;
 document.addEventListener('DOMContentLoaded',function(){
  if(!window.matchMedia('(max-width:768px)').matches)return;
  var m=document.querySelector('#main-column'),t1=m&&m.querySelector('h1');if(!t1||m.querySelector('.kgr-sum'))return;
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e;}
  var w=t1.textContent.trim().split('　');
  if(w.length===2){t1.textContent='';t1.appendChild(el('span','kgr-t1',w[0]));t1.appendChild(el('span','kgr-t2',w[1]));}
  /* 上部の満足度の画像（支給 2026-12-16。数字は先方が管理） */
  var tp=el('img','kgr-top');tp.alt='お客様満足度99%　当サイト★3以上のお客様の割合（2026/12/15現在）';tp.width=1482;tp.height=565;tp.src='https://koudengaeshi-sp.vercel.app/sp/img/review-99.jpg';t1.parentNode.insertBefore(tp,t1.nextSibling);
  var top=m.querySelector('.pageNav_top .pageL'),bot=m.querySelector('.pageNav .pageL');
  var c=top&&top.textContent.match(/(\d+)件\s*[～〜~]\s*(\d+)件（全(\d+)件）/);
  /* 平均点は data-avg（PC版トップと同じ値）、件数は一覧に出ている実数 */
  var r=document.querySelector('.kgt-rev[data-avg]'),a=r?parseFloat(r.getAttribute('data-avg')):0;
  if(c&&a>0&&a<=5){var s=el('div','kgr-sum');s.appendChild(el('span','kgr-avg',a.toFixed(2)));
   var st=el('span','kgr-st'),f=el('i');st.setAttribute('role','img');st.setAttribute('aria-label','5点中'+a.toFixed(2)+'点');
   f.style.width=(a/5*100)+'%';st.appendChild(f);s.appendChild(st);s.appendChild(el('span','kgr-cnt',c[3]+'件'));
   t1.parentNode.insertBefore(s,tp.nextSibling);}
  [].forEach.call(m.querySelectorAll('.reviewTxt ul li'),function(l){if(l.querySelector('img'))return;
   if(/^投稿日/.test(l.textContent.trim())){l.className+=' kgr-date';l.textContent=l.textContent.trim().replace(/^投稿日：/,'');}else l.className+=' kgr-name';});
  [].forEach.call(m.querySelectorAll('.ttlArea'),function(t){if(!t.textContent.trim())t.className+=' kgr-hide';});
  if(c){var tx=c[1]+'～'+c[2]+'件（全'+c[3]+'件）';
   var keep=el('div','kgr-hide');while(top.firstChild)keep.appendChild(top.firstChild);top.appendChild(el('span','kgr-nb',c[1]+'～'+c[2]+'件'));top.appendChild(el('span','kgr-nb','（全'+c[3]+'件）'));top.appendChild(keep);
   if(bot){var fm=bot.querySelector('form'),n=el('div','kgr-pg'),v=el('div','kgr-pg kgr-mv'),u=el('div','kgr-pg kgr-sub');
    [].slice.call(bot.querySelectorAll('a,strong')).forEach(function(x){if(fm&&fm.contains(x))return;var t=x.textContent.trim();
     if(/^\d+$/.test(t))n.appendChild(x);else if(t==='前へ'||t==='次へ'){x.className=t==='前へ'?'kgr-prev':'kgr-next';v.appendChild(x);}else u.appendChild(x);});
    var d=el('div','kgr-hide');while(bot.firstChild)d.appendChild(bot.firstChild);
    bot.appendChild(el('span','',tx));[n,v,u].forEach(function(x){if(x.children.length)bot.appendChild(x);});if(fm)bot.appendChild(fm);}
  }
 });
}catch(e){}})();
