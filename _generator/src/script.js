(()=>{const d=document,$=(s,c=d)=>c.querySelector(s),$$=(s,c=d)=>[...c.querySelectorAll(s)];
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;d.documentElement.classList.add('js');
/* intro: drapes part (home only, once per session) */
const veil=$('.veil');if(veil){let seen=false;try{seen=sessionStorage.getItem('nest-intro')}catch(e){}
 if(RM||seen){veil.remove()}else{try{sessionStorage.setItem('nest-intro','1')}catch(e){}veil.hidden=false;d.body.style.overflow='hidden';
  const end=()=>{if(!veil.isConnected||veil.classList.contains('gone'))return;veil.classList.add('gone');d.body.style.overflow='';setTimeout(()=>veil.remove(),700)};
  requestAnimationFrame(()=>requestAnimationFrame(()=>veil.classList.add('go')));setTimeout(end,2200);veil.addEventListener('click',end);addEventListener('keydown',end,{once:true})}}
/* header, sash progress, mobile bar, CTA word drift */
const hdr=$('.hdr'),mbar=$('.mbar'),word=$('.cta-word');
const onS=()=>{const y=scrollY,h=d.documentElement.scrollHeight-innerHeight;hdr&&hdr.classList.toggle('sc',y>10);d.documentElement.style.setProperty('--sp',h>0?(y/h).toFixed(4):0);mbar&&mbar.classList.toggle('show',y>500);
 if(word&&!RM){const r=word.parentElement.getBoundingClientRect();word.style.setProperty('--p',((innerHeight-r.top)/(innerHeight+r.height)-.5).toFixed(3))}
 const sc=$('.seat');if(sc){const r=sc.getBoundingClientRect();const q=Math.min(1,Math.max(0,(innerHeight*.75-r.top)/r.height));sc.style.setProperty('--q',q.toFixed(3));$$('.seat-st',sc).forEach((s,i,a)=>{if(q>=i/(a.length)-.02)s.classList.add('lit')})}};
addEventListener('scroll',onS,{passive:true});onS();
/* burger */
const bg=$('.burger'),mn=$('#mnav');if(bg){const set=o=>{bg.setAttribute('aria-expanded',o);mn.classList.toggle('open',o);mn.setAttribute('aria-hidden',!o);d.body.classList.toggle('menu',o);d.body.style.overflow=o?'hidden':''};
 bg.addEventListener('click',()=>set(bg.getAttribute('aria-expanded')!=='true'));addEventListener('keydown',e=>{if(e.key==='Escape'&&mn.classList.contains('open')){set(false);bg.focus()}});$$('a',mn).forEach(a=>a.addEventListener('click',()=>set(false)))}
/* split headings */
$$('.split-h').forEach(h=>{if(RM)return;const walk=n=>{[...n.childNodes].forEach(c=>{if(c.nodeType===3&&c.textContent.trim()){const f=d.createDocumentFragment();c.textContent.split(/(\s+)/).forEach(t=>{if(!t)return;if(/^\s+$/.test(t)){f.append(t);return}const w=d.createElement('span');w.className='w';const s=d.createElement('span');s.textContent=t;w.append(s);f.append(w)});c.replaceWith(f)}else if(c.nodeType===1&&!c.classList.contains('sr'))walk(c)})};walk(h);$$('.w',h).forEach((w,i)=>w.style.setProperty('--i',i))});
/* reveals */
const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');$$('.split-h',en.target).forEach(x=>x.classList.add('in'));io.unobserve(en.target)}}),{rootMargin:'0px 0px -8% 0px'});
$$('[data-r],.split-h').forEach(el=>RM?el.classList.add('in'):io.observe(el));
/* signature: banquet table color stories */
const tp=$('.tp');if(tp){const sws=$$('.sw',tp),sl=$$('.tp-slide',tp),tn=$('[data-tn]',tp),tl=$('[data-tl]',tp),glow=$('.hero-glow');let i=0,user=false,vis=true,hov=false,t;
 const sel=(n,focus)=>{i=(n+sws.length)%sws.length;const b=sws[i];sws.forEach((s,k)=>{s.setAttribute('aria-selected',k===i);s.tabIndex=k===i?0:-1});if(focus)b.focus();
  tp.style.setProperty('--c1',b.dataset.c1);tp.style.setProperty('--c2',b.dataset.c2);if(glow)glow.style.setProperty('--c1',b.dataset.c1);
  sl.forEach(s=>{const on=s.dataset.k===b.dataset.k;s.classList.toggle('on',on);if(on){const im=$('img',s);if(im)im.loading='eager'}});tn.textContent=b.dataset.n;tl.textContent=b.dataset.name};
 sws.forEach((b,k)=>{b.addEventListener('click',()=>{user=true;sel(k)});b.addEventListener('keydown',e=>{const m={ArrowRight:1,ArrowDown:1,ArrowLeft:-1,ArrowUp:-1}[e.key];if(m){e.preventDefault();user=true;sel(i+m,true)}if(e.key==='Home'){e.preventDefault();sel(0,true)}if(e.key==='End'){e.preventDefault();sel(sws.length-1,true)}})});
 tp.addEventListener('mouseenter',()=>hov=true);tp.addEventListener('mouseleave',()=>hov=false);tp.addEventListener('focusin',()=>hov=true);tp.addEventListener('focusout',()=>hov=false);
 new IntersectionObserver(es=>vis=es[0].isIntersecting).observe(tp);
 setTimeout(()=>sl.forEach(s=>{const im=$('img',s);if(im)im.loading='eager'}),1500);
 if(!RM)t=setInterval(()=>{if(!user&&vis&&!hov&&!d.hidden)sel(i+1)},4200)}
/* looks picker tabs */
$$('.lp').forEach(lp=>{const tabs=$$('[role=tab]',lp);const sel=(n,f)=>{tabs.forEach((t,k)=>{const on=k===n;t.setAttribute('aria-selected',on);t.tabIndex=on?0:-1;const p=d.getElementById(t.getAttribute('aria-controls'));p.hidden=!on;if(on){$$('img',p).forEach(im=>im.loading='eager');$$('[data-r]',p).forEach(x=>x.classList.add('in'))}});if(f)tabs[n].focus()};
 tabs.forEach((t,k)=>{t.addEventListener('click',()=>sel(k));t.addEventListener('keydown',e=>{const m={ArrowRight:1,ArrowLeft:-1}[e.key];if(m){e.preventDefault();sel((k+m+tabs.length)%tabs.length,true)}})})});
/* bare / dressed toggle */
$$('.cv').forEach(c=>{const bs=$$('[data-cv]',c),fs=$$('.cv-f',c);bs.forEach(b=>b.addEventListener('click',()=>{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));fs.forEach((f,k)=>f.classList.toggle('on',k==b.dataset.cv))}))});
/* save-the-date month */
$$('[data-month]').forEach(m=>{m.textContent=new Date().toLocaleString('en-US',{month:'long'})});
/* gallery filters + lightbox */
const gal=$('.gal');if(gal){const items=$$('.gi',gal);const chips=$$('.gf button');
 const filt=f=>{chips.forEach(c=>c.setAttribute('aria-pressed',c.dataset.f===f));items.forEach(it=>it.hidden=!(f==='all'||it.dataset.l===f))};
 chips.forEach(c=>c.addEventListener('click',()=>{filt(c.dataset.f);history.replaceState(null,'',c.dataset.f==='all'?location.pathname:'#'+c.dataset.f)}));
 const h=location.hash.slice(1);if(h&&chips.some(c=>c.dataset.f===h))filt(h);
 const lb=$('.lb'),li=$('img',lb),lc=$('figcaption',lb);let cur=0,list=[],last;
 const show=n=>{cur=(n+list.length)%list.length;const b=list[cur];li.src=b.dataset.full;li.alt=b.dataset.cap;lc.textContent=b.dataset.cap};
 const open=b=>{list=$$('.gi:not([hidden]) .gi-b',gal);last=b;show(list.indexOf(b));lb.hidden=false;d.body.style.overflow='hidden';$('.lb-x',lb).focus()};
 const close=()=>{lb.hidden=true;d.body.style.overflow='';last&&last.focus()};
 $$('.gi-b',gal).forEach(b=>b.addEventListener('click',()=>open(b)));
 $('.lb-x',lb).addEventListener('click',close);$('.lb-p',lb).addEventListener('click',()=>show(cur-1));$('.lb-n',lb).addEventListener('click',()=>show(cur+1));
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 lb.addEventListener('keydown',e=>{if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1);if(e.key==='Tab'){const f=$$('button',lb);const a=f.indexOf(d.activeElement);e.preventDefault();f[(a+(e.shiftKey?-1:1)+f.length)%f.length].focus()}});
 let sx=null;lb.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});lb.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40)show(cur+(dx<0?1:-1));sx=null})}
/* inquiry form -> message text */
const f=$('#inq');if(f){const q=new URLSearchParams(location.search),lk=q.get('look'),ls=$('#f-look');if(lk&&[...ls.options].some(o=>o.value===lk))ls.value=lk;
 const ev=q.get('event');if(ev){const es=$('#f-ev');[...es.options].forEach(o=>{if(o.textContent.toLowerCase()===ev.toLowerCase())es.value=o.value})}
 f._build=()=>{const v=id=>($('#'+id).value||'').trim();const dt=v('f-date')?new Date(v('f-date')+'T12:00').toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric',year:'numeric'}):'flexible';
  return `Hi! I'd like to ask about The Eagle's Nest for an event.\n\nName: ${v('f-name')}\nPhone: ${v('f-phone')}\nEvent: ${$('#f-ev').value}\nDate: ${dt}\nGuests: about ${v('f-guests')||'?'}\nLook: ${ls.options[ls.selectedIndex].textContent}\n${v('f-notes')?'\nNotes: '+v('f-notes')+'\n':''}\nWhat dates are open, and what would pricing look like?`};
 f.addEventListener('submit',e=>{e.preventDefault();const er=$('.err',f);const miss=$$('[required]',f).filter(x=>!x.value.trim());if(miss.length){er.hidden=false;er.textContent='Please add your '+miss.map(x=>x.name).join(' and ')+'.';miss[0].focus();return}er.hidden=true;const o=$('.out',f);$('#f-out').value=f._build();o.hidden=false;$('#f-out').focus()});
 $('[data-copy]',f).addEventListener('click',async e=>{const t=$('#f-out');try{await navigator.clipboard.writeText(t.value)}catch(_){t.select();d.execCommand('copy')}$('span',e.currentTarget).textContent='Copied!'})}
/* pill */
$$('.pill button').forEach(b=>b.addEventListener('click',e=>{e.preventDefault();e.stopPropagation();b.parentElement.remove()}));
/* easter egg: type "cheers" */
let buf='';addEventListener('keydown',e=>{if(e.target.closest&&e.target.closest('input,textarea,select'))return;buf=(buf+(e.key||'')).slice(-6).toLowerCase();if(buf==='cheers'){buf='';
 const g='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3h8l-1 7a3 3 0 0 1-6 0zM12 13v7M8.5 21h7"/></svg>';
 const c=d.createElement('div');c.className='cheers';c.setAttribute('aria-hidden','true');c.innerHTML=`<div class="cg"><span class="g1">${g}</span><span class="g2">${g}</span></div><b>Cheers!</b>`;
 if(!RM)for(let k=0;k<46;k++){const p=d.createElement('i');p.className='cf';p.style.left=Math.random()*100+'vw';p.style.animationDelay=Math.random()*.9+'s';p.style.opacity=.6+Math.random()*.4;c.append(p)}
 d.body.append(c);setTimeout(()=>c.remove(),3400)}});
})();
