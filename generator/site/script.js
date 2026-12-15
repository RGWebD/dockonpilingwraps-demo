(()=>{const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const TEL='+19048269179',MAIL='dockonjax@gmail.com';
const tap=(b,act)=>{let armed=false,pt=false;
  b.addEventListener('pointerdown',e=>{if(e.button!==0)return;armed=true;pt=true;b.classList.add('pressed');try{b.setPointerCapture(e.pointerId)}catch(_){}});
  b.addEventListener('pointerup',e=>{b.classList.remove('pressed');if(!armed)return;armed=false;const r=b.getBoundingClientRect();if(e.clientX>=r.left-14&&e.clientX<=r.right+14&&e.clientY>=r.top-14&&e.clientY<=r.bottom+14)act()});
  b.addEventListener('pointercancel',()=>{armed=false;b.classList.remove('pressed')});
  b.addEventListener('click',e=>{if(pt&&e.detail!==0){pt=false;return}act()})};
// intro
const it=$('.intro');if(it){if(RM||sessionStorage.getItem('do-intro')){it.remove()}else{sessionStorage.setItem('do-intro','1');it.hidden=false;const end=()=>{if(!it.isConnected)return;it.classList.add('out');setTimeout(()=>it.remove(),500);removeEventListener('keydown',end)};it.addEventListener('click',end);addEventListener('keydown',end);setTimeout(end,2000)}}
// menu
const bg=$('.burger'),mn=$('#mnav');if(bg)bg.addEventListener('click',()=>{const o=bg.getAttribute('aria-expanded')!=='true';bg.setAttribute('aria-expanded',o);mn.hidden=!o;bg.setAttribute('aria-label',o?'Close menu':'Open menu')});
// piling frame
$$('[data-frame]').forEach(fr=>{const sl=$$('.fs',fr),nails=$$('.f-nails i',fr);let i=0,t,manualUntil=0;
 const show=j=>{sl[i].classList.remove('on');i=j;sl[i].classList.add('on');nails.forEach((n,k)=>n.classList.toggle('on',k===i))};show(0);
 const go=d=>{const j=(i+d+sl.length)%sl.length;$('img',sl[j]).loading='eager';show(j);if(!RM){fr.classList.remove('sheen');void fr.offsetWidth}};
 let vis=true;new IntersectionObserver(e=>vis=e[0].isIntersecting).observe(fr);
 const auto=()=>{clearInterval(t);if(!RM&&sl.length>1)t=setInterval(()=>{if(!document.hidden&&!fr.matches(':hover')&&!fr.querySelector(':focus-visible')&&Date.now()>manualUntil&&vis)go(1)},6000)};
 $$('[data-fnav]',fr).forEach(b=>{if(sl.length<2){b.hidden=true;return}tap(b,()=>{manualUntil=Date.now()+8000;go(+b.dataset.fnav);auto()})});
 setTimeout(()=>sl.forEach(s=>$('img',s).loading='eager'),1500);auto()});
// before/after
$$('[data-ba]').forEach(b=>{const r=$('.ba-range',b);const set=()=>b.style.setProperty('--p',r.value+'%');r.addEventListener('input',set);set()});
// quote form: email or text
$$('[data-quote]').forEach(f=>{let via='mail';$$('button[type=submit]',f).forEach(b=>b.addEventListener('click',()=>via=b.dataset.via));
 f.addEventListener('submit',e=>{e.preventDefault();const v=n=>(f.elements[n].value||'').trim();const note=$('.qf-note',f);
  if(!v('name')||!v('phone')){note.textContent='Please add your name and phone so we can reach you.';(v('name')?f.elements.phone:f.elements.name).focus();return}
  const lines=[`Name: ${v('name')}`,`Phone: ${v('phone')}`,`Service: ${v('service')}`,`Dock city: ${v('city')||'—'}`,`Details: ${v('msg')||'—'}`];
  if(via==='sms'){location.href=`sms:${TEL}?&body=${encodeURIComponent('Quote request\n'+lines.join('\n'))}`;note.textContent='Opening your messages app…'}
  else{location.href=`mailto:${MAIL}?subject=${encodeURIComponent('Quote request from '+v('name'))}&body=${encodeURIComponent(lines.join('\n'))}`;note.textContent='Opening your email app…'}
  f._last=via})});
// gallery filter + lightbox
const gts=$$('.gt');gts.forEach((c,n)=>c.addEventListener('click',()=>{gts.forEach(x=>{x.classList.toggle('on',x===c);x.setAttribute('aria-pressed',x===c)});$$('.gtile').forEach(g=>g.hidden=!(n===0||g.dataset.gcats.split(' ').includes(String(n))))}));
const lb=$('.lb');if(lb){let list=[],k=0;const im=$('img',lb);const open=j=>{k=(j+list.length)%list.length;const s=list[k];im.src=(s.currentSrc||s.src).replace('-800.','-1600.');im.alt=s.alt};
 const close=()=>{lb.hidden=true;document.body.style.overflow=''};
 $$('.gtile').forEach(b=>b.addEventListener('click',()=>{list=$$('.gtile:not([hidden]) img');open(list.indexOf($('img',b)));lb.hidden=false;document.body.style.overflow='hidden';$('.lb-x',lb).focus()}));
 $('.lb-x',lb).addEventListener('click',close);$$('[data-lb]',lb).forEach(b=>b.addEventListener('click',()=>open(k+ +b.dataset.lb)));
 lb.addEventListener('click',e=>{if(e.target===lb)close()});
 addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowRight')open(k+1);if(e.key==='ArrowLeft')open(k-1)})}
// reveals
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.15});
if(!RM)$$('.svc-c,.rv,.st,.fq,.rel-c,.gtile,.qf,.ps,.stack-ph,.ba').forEach((el,j)=>{const r=el.getBoundingClientRect();if(r.top>innerHeight){el.classList.add('reveal');el.style.transitionDelay=(j%4)*70+'ms';io.observe(el)}});
// scroll meter + steps
const D=document.documentElement,rail=$('.st-rail'),stp=$$('.steps .st');let tk=false;
const onS=()=>{tk=false;D.style.setProperty('--sp',(scrollY/Math.max(1,D.scrollHeight-innerHeight)).toFixed(4));
 if(rail){const r=rail.getBoundingClientRect();const q=Math.max(0,Math.min(1,(innerHeight*.85-r.top)/(innerHeight*.6)));rail.style.setProperty('--q',q.toFixed(3));stp.forEach((s,j)=>{if(q>=(j+.3)/stp.length)s.classList.add('on')})}};
addEventListener('scroll',()=>{if(!tk){tk=true;requestAnimationFrame(onS)}},{passive:true});onS();
// bubbles rising like under the dock
$$('canvas.bubbles').forEach(cv=>{const cx=cv.getContext('2d');let W,H,ps=[],run=false;const DPR=Math.min(2,devicePixelRatio||1);
 const size=()=>{W=cv.clientWidth;H=cv.clientHeight;cv.width=W*DPR;cv.height=H*DPR;cx.setTransform(DPR,0,0,DPR,0,0);ps=[];for(let k=0;k<Math.min(70,Math.round(W/18));k++)ps.push({x:Math.random()*W,y:Math.random()*H,r:.8+Math.random()*3.2,s:.15+Math.random()*.5,p:Math.random()*6.28})};
 const draw=t=>{cx.clearRect(0,0,W,H);for(const q of ps){q.y-=q.s;if(q.y<-6){q.y=H+6;q.x=Math.random()*W}cx.globalAlpha=.18+.25*(Math.sin(t/900+q.p)+1)/2;cx.strokeStyle='#bfe6ee';cx.lineWidth=1.2;cx.beginPath();cx.arc(q.x+Math.sin(t/1800+q.p)*10,q.y,q.r,0,7);cx.stroke()}cx.globalAlpha=1};
 const loop=t=>{if(!run)return;draw(t);requestAnimationFrame(loop)};
 size();draw(0);addEventListener('resize',()=>{size();draw(performance.now())});
 if(!RM)new IntersectionObserver(e=>{const v=e[0].isIntersecting;if(v&&!run){run=true;requestAnimationFrame(loop)}else if(!v)run=false}).observe(cv)});
// easter egg: type wrap
let buf='';addEventListener('keydown',e=>{if(e.target.closest('input,textarea,select'))return;buf=(buf+e.key.toLowerCase()).slice(-4);if(buf==='wrap'){const d=document.createElement('div');d.className='egg';d.innerHTML="<b>Wrap 'em or lose 'em!</b>";document.body.appendChild(d);setTimeout(()=>d.remove(),3500)}});
})();
