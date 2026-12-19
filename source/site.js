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
