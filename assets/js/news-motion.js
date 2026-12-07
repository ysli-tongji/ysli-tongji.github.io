
function measureNews(){
 for(const card of document.querySelectorAll('.news-card')){
  const excerpt=card.querySelector('.news-excerpt'), button=card.querySelector('.news-expand');
  if(!excerpt || !excerpt.clientHeight)continue;
  const over=excerpt.scrollHeight>excerpt.clientHeight+1;
  excerpt.classList.toggle('is-long',over);
  button.hidden=!over;
  const english=card.closest('.i18n-en-block')!==null;
  button.textContent=card.classList.contains('is-open')?(english?'Collapse':'收起'):(english?'Read more':'展开');
 }
}
const observer=new ResizeObserver(measureNews);
for(const excerpt of document.querySelectorAll('.news-excerpt'))observer.observe(excerpt);
for(const button of document.querySelectorAll('.news-expand'))button.addEventListener('click',()=>{
 const card=button.closest('.news-card'),open=card.classList.toggle('is-open');
 button.setAttribute('aria-expanded',String(open));
 if(!open)card.querySelector('.news-excerpt').scrollTop=0;
 measureNews();
});
measureNews();

const originalNav=document.querySelector('#site-nav .visible-links');
const pill=document.createElement('span');pill.className='nav-fusion';pill.setAttribute('aria-hidden','true');originalNav.append(pill);
let hoverLink=null,selected=null,lastX=null;
function paintNav(){
 const link=hoverLink||selected||originalNav.querySelector('a.nav--active')||originalNav.querySelector('a');
 if(!link||!originalNav.contains(link)||!link.getClientRects().length){pill.classList.remove('ready');return;}
 const rect=link.getBoundingClientRect(),parent=originalNav.getBoundingClientRect();
 const x=rect.left-parent.left-6;
 pill.style.setProperty('--x',x+'px');pill.style.setProperty('--y',(rect.top-parent.top-4)+'px');
 pill.style.setProperty('--w',(rect.width+12)+'px');pill.style.setProperty('--h',(rect.height+8)+'px');
 if(lastX!==null&&Math.abs(x-lastX)>8){pill.style.setProperty('--origin',x>lastX?'right center':'left center');pill.classList.remove('blend');void pill.offsetWidth;pill.classList.add('blend')}
 lastX=x;pill.classList.add('ready');
}
for(const link of originalNav.querySelectorAll('a')){
 link.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse'){hoverLink=link;paintNav()}});
 link.addEventListener('pointerleave',()=>{hoverLink=null;paintNav()});
 link.addEventListener('focus',()=>{hoverLink=link;paintNav()});
 link.addEventListener('blur',()=>{hoverLink=null;paintNav()});
 link.addEventListener('click',()=>{selected=link;paintNav()});
}
new ResizeObserver(paintNav).observe(originalNav);
new MutationObserver(changes=>{if(!changes.some(change=>change.target.matches('a')))return;const active=originalNav.querySelector('a.nav--active');if(active)selected=active;paintNav()}).observe(originalNav,{subtree:true,attributes:true,attributeFilter:['class']});
const hashLink=[...originalNav.querySelectorAll('a')].find(link=>link.hash===location.hash);
if(hashLink)selected=hashLink;
paintNav();
document.addEventListener('click',event=>{
 const control=event.target.closest('button,.news-card a,#site-nav a');
 if(!control||matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 const bounds=control.getBoundingClientRect(),ripple=document.createElement('span');
 ripple.className='click-ripple';
 ripple.style.setProperty('--diameter',2*Math.hypot(bounds.width,bounds.height)+'px');
 ripple.style.setProperty('--x',(event.detail?event.clientX-bounds.left:bounds.width/2)+'px');
 ripple.style.setProperty('--y',(event.detail?event.clientY-bounds.top:bounds.height/2)+'px');
 control.append(ripple);
 ripple.addEventListener('animationend',()=>ripple.remove(),{once:true});
});
