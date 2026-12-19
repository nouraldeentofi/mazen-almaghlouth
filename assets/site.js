
(()=>{
const d=document, root=d.documentElement, RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
root.classList.add('js');
/* reveal on view */
const rv=[...d.querySelectorAll('[data-reveal]')];
if('IntersectionObserver' in window && !RM){
  const io=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{rootMargin:'0px 0px -8% 0px',threshold:.12});
  rv.forEach(el=>io.observe(el));
} else rv.forEach(el=>el.classList.add('in'));
/* count up (tabular, fixed width so nothing moves) */
const fmt=(v,dec,loc)=>v.toLocaleString(loc,{minimumFractionDigits:dec,maximumFractionDigits:dec});
const cnt=[...d.querySelectorAll('[data-count]')];
const runCount=el=>{const to=parseFloat(el.dataset.count),dec=+(el.dataset.dec||0),loc=el.dataset.loc||'en-US',dur=+(el.dataset.dur||1400);
  if(RM){el.textContent=fmt(to,dec,loc);return;} const t0=performance.now();
  const step=t=>{const p=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-p,3);el.textContent=fmt(to*e,dec,loc);if(p<1)requestAnimationFrame(step);};requestAnimationFrame(step);};
if('IntersectionObserver' in window){const io2=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){runCount(e.target);io2.unobserve(e.target);}})},{threshold:.6});cnt.forEach(el=>io2.observe(el));}
else cnt.forEach(runCount);
/* header state + progress */
const hd=d.querySelector('[data-header]'), pr=d.querySelector('[data-progress]');
let lastY=scrollY, ticking=false;
const onScroll=()=>{const y=scrollY; if(hd){hd.classList.toggle('scrolled',y>24);} if(pr){const h=d.documentElement.scrollHeight-innerHeight;pr.style.transform=`scaleX(${h>0?Math.min(1,y/h):0})`;} root.style.setProperty('--sy',y); lastY=y; ticking=false;};
addEventListener('scroll',()=>{if(!ticking){ticking=true;requestAnimationFrame(onScroll);}},{passive:true}); onScroll();
/* pause CSS animations offscreen */
const live=[...d.querySelectorAll('[data-live]')];
if('IntersectionObserver' in window){const io3=new IntersectionObserver(es=>{es.forEach(e=>e.target.classList.toggle('paused',!e.isIntersecting))});live.forEach(el=>io3.observe(el));}
/* remember language */
d.querySelectorAll('[data-lang-switch]').forEach(a=>a.addEventListener('click',()=>{try{localStorage.setItem('lang',a.dataset.langSwitch)}catch(e){}}));
/* CONFIG: hide empty contact items */
const C=window.CONFIG||{};
d.querySelectorAll('[data-cfg]').forEach(el=>{const k=el.dataset.cfg,v=C[k]; if(!v){el.hidden=true;return;}
  if(k==='whatsapp'){el.href='https://wa.me/'+v+(el.dataset.msg?('?text='+encodeURIComponent(el.dataset.msg)):'');}
  else if(k==='email'){el.href='mailto:'+v; const t=el.querySelector('[data-val]'); if(t)t.textContent=v;}
  else if(k==='phone'){el.href='tel:+'+v; const t=el.querySelector('[data-val]'); if(t)t.textContent='+'+v;}
  else el.href=v;});
})();

/* Mazen AlMaghlouth — behaviour */
(()=>{
const d=document, RM=matchMedia('(prefers-reduced-motion: reduce)').matches, page=d.body.dataset.page;
try{const pref=localStorage.getItem('lang'), isEn=d.documentElement.lang==='en';
  if(page==='home'&&pref&&!d.referrer.includes(location.host)){ if(pref==='en'&&!isEn) location.replace('en/'); else if(pref==='ar'&&isEn) location.replace('../'); }}catch(e){}

/* metro doors slide open */
const doors=d.querySelector('.doors'); if(doors) setTimeout(()=>doors.classList.add('open'),RM?0:120);

/* phone line nav: the train glides from the last station to this one */
const ln=d.querySelector('.line-nav');
if(ln){const at=+getComputedStyle(ln).getPropertyValue('--at');let from=null;try{from=sessionStorage.getItem('mz-at');sessionStorage.setItem('mz-at',at);}catch(e){}
  if(from!==null&&+from!==at&&!RM){ln.style.setProperty('--from',from);ln.classList.add('from');requestAnimationFrame(()=>requestAnimationFrame(()=>ln.classList.remove('from')));}}

/* career: rail fills, train rides, "you are at" panel follows */
const list=d.querySelector('.stations');
if(list){const rail=list.querySelector('.rail'),fill=list.querySelector('.rail-fill'),tr=list.querySelector('.rtrain'),stns=[...list.querySelectorAll('.stn')];
  const yr=d.querySelector('.now-yr'),org=d.querySelector('.now-org');
  const data=stns.map(s=>({y:s.querySelector('.yr').textContent.trim().split(/\s*[–-]\s*/)[0],o:(s.querySelector('.stn-org')||s.querySelector('h2')).textContent.trim()}));
  let tick=false;
  const upd=()=>{tick=false;const r=rail.getBoundingClientRect(),mid=innerHeight*.5,p=Math.max(0,Math.min(1,(mid-r.top)/r.height));
    fill.style.setProperty('--fill',p.toFixed(4));tr.style.setProperty('--ty',(p*(r.height-36)).toFixed(1)+'px');
    let k=0;stns.forEach((s,i)=>{if(s.getBoundingClientRect().top<mid)k=i;});
    stns.forEach((s,i)=>s.classList.toggle('at',i===k));
    if(yr&&yr.dataset.k!=k){yr.dataset.k=k;yr.textContent=data[k].y;org.textContent=data[k].o;}};
  addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(upd);}},{passive:true});addEventListener('resize',upd);upd();}

/* home line strip arrows */
const sw=d.querySelector('.strip-wrap');
if(sw){const step=()=>{const c=sw.querySelector('.sst');return c?c.getBoundingClientRect().width+16:260;};const rtl=d.dir==='rtl';
  d.querySelector('.strip-nav .next').addEventListener('click',()=>sw.scrollBy({left:(rtl?-1:1)*step(),behavior:RM?'auto':'smooth'}));
  d.querySelector('.strip-nav .prev').addEventListener('click',()=>sw.scrollBy({left:(rtl?1:-1)*step(),behavior:RM?'auto':'smooth'}));}
/* departures board clock (Riyadh time) */
const clocks=[...d.querySelectorAll('.clock')];
if(clocks.length){const tick=()=>{try{const t=new Intl.DateTimeFormat('en-GB',{hour:'2-digit',minute:'2-digit',hour12:false,timeZone:'Asia/Riyadh'}).format(new Date());clocks.forEach(c=>c.textContent=t);}catch(e){}};tick();setInterval(tick,15000);}
/* departures board: rows light up one after another */
d.querySelectorAll('.board').forEach(board=>{if(RM)return;const rows=[...board.querySelectorAll('.row')];let k=-1;
  setInterval(()=>{if(board.classList.contains('paused')||d.hidden)return;rows.forEach(r=>r.classList.remove('hot'));k=(k+1)%rows.length;rows[k].classList.add('hot');},1900);});
})();
