{
const d=document,P=d.querySelector('.kgp-pc'),K=d.getElementById('kg'),Q=(s,r=K)=>[...r.querySelectorAll(s)],E=Q('a[id],h4,p,a[target]',P),F=Q('a[target]',P),
R=(a,b)=>`<tr><th>${a}<td>${b}`,Z=(a,b)=>`<span>閉じた状態：縦${a}</span><span>開いた状態：縦${b}</span>`,N=n=>`<a id=aisatsu${n}></a>`,X=e=>e.textContent.trim(),
f=i=>{const a=F[i].cloneNode(true);a.className='k-fig';return a.outerHTML},
/* 画像の手前にある見出し・目印・説明を、PC用の本文から読む */
g=i=>{let k=E.indexOf(F[i]),o={},e;while(k--&&!(e=E[k]).target){if(e.tagName=='P')o.p=o.p||X(e);else if(e.tagName=='H4')o.h=o.h||X(e);else if(o.h){o.a=e.id.slice(7);break}}return o},
Y=(h,u,z)=>`${h}<table>${R('用途',u)+R('宗教','宗教を問わずお使いいただけます')+R(...z)}</table>`,
W={
t:()=>`<div class=k-toc><div class=k-mo>目次</div><ul class=k-ml>${Q('#menu_left a',P).map(a=>{const t=X(a),m=/^(.)．([^（]*)(.*)/.exec(t),h=`><a href=${a.hash}>`;return '<li'+(m?`${h}<i>${m[1].normalize('NFKC')}</i><span>${m[2]}</span>${m[3]&&`<small>${m[3]}</small>`}`:` class=k-2${h}${t}`)+'</a>'}).join('')}</ul></div>`,
h:(n,c)=>{const e=P.querySelector(`#aisatsu${n}~h3`);return `${N(n)}<h3>${X(e).split('（')[0]}</h3>`+(c?`<ul class=k-l>${e.nextElementSibling.innerHTML.replace(/<br>/g,'').split('◇').slice(1,+c+1).map(x=>'<li><i>◇</i>'+x).join('')}</ul>`:'')},
p:()=>'<div class=k-up><a href=#>ページトップへ</a></div>',
c:t=>`<span><svg viewBox="0 0 24 24"><circle cx=12 cy=12 r=11 /><path d="M7.5 12.3l3.2 3.2 6-6.3"/></svg>${t}</span>`,
f:i=>{const o=g(i),s=/^▼/.test(o.h);return `${s?'':N(o.a)}<h4${s?' class=k-s':''}>${o.h}</h4>`+f(i)},
g:i=>`<div>${W.f(i)}</div>`,
i:(i,u,s)=>{const o=g(i);return `<div class="k-it k-${s||0}">${N(o.a)+f(i)}${Y(`<h4>${o.h.replace(/▼ */,'')}</h4><p>${o.p.split('◇')[1]}</p>`,u,['サイズ',s==2?'縦21cm×横17cm':s?Z('12cm×横7.5cm','12cm×横15cm'):Z('21cm×横10.5cm','21cm×横17cm')])}</div>`},
s:(i,j)=>`<div class="k-it k-3">${N(4)+N(6)}<div class=k-tr>${f(i).replace(/housho-2018-1030/g,'kg_housho_photo')+f(j)}</div><div class=k-nav><button aria-label=前の画像></button><span></span><button aria-label=次の画像></button></div>${Y('<h4>法事用挨拶状</h4>','法事',['仕様','和紙調の奉書に印刷し、封筒にお入れいたします。'])}<div class=k-note>こちらの挨拶状をご希望の場合は、ご注文時の通信欄に<em>「奉書タイプ・法事用」</em>とご記載ください。</div></div>`
};
Q('u').forEach(u=>{const [a,...b]=u.textContent.split('|');u.outerHTML=W[a](...b)});
/* 目次の小項目と備考の開け閉め */
const B=(p,c,n)=>{const b=d.createElement('button'),s=o=>{p.classList.toggle('k-open',o);b.ariaExpanded=o;b.ariaLabel=n+(o?'を閉じる':'を開く');c.forEach(x=>x.hidden=!o)};b.className='k-tg';p.append(b);s(false);(p.tagName=='DT'?p:b).onclick=()=>s(!p.classList.contains('k-open'))};
Q('.k-ml li:not(.k-2)').forEach(l=>{let c=[],n=l;while((n=n.nextElementSibling)&&n.className)c.push(n);if(c[0]){l.className='k-has';B(l,c,'小項目')}});
Q('dt').forEach(t=>B(t,[t.nextElementSibling],'答え'));
const t=Q('.k-tr')[0],v=Q('.k-nav>*'),U=()=>{const i=Math.round(t.scrollLeft/(t.clientWidth||1));v[1].textContent=i+1+' / 2';v[0].disabled=!i;v[2].disabled=i};
v[0].onclick=v[2].onclick=e=>t.scrollTo({left:e.target==v[2]?t.clientWidth:0,behavior:'smooth'});t.onscroll=U;U();
d.addEventListener('DOMContentLoaded',()=>{
if(!matchMedia('(max-width:768px)').matches)return;
Q('a',P).forEach(x=>x.id=x.name='');
const h=location.hash&&d.getElementById(location.hash.slice(1)),a=d.querySelector('#Journal h2 a'),x=X(a).split('　');if(h)setTimeout(()=>h.scrollIntoView());
if(x[1])a.innerHTML=`<span class=k-t1>${x[0]}</span><span class=k-t2>${x[1]}</span>`
})}
