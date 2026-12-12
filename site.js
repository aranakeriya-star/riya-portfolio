var b=document.getElementById('mb'),n=document.getElementById('nav'),t=document.getElementById('top');
b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
addEventListener('scroll',function(){t.classList.toggle('on',scrollY>360)},{passive:true});
t.addEventListener('click',function(){scrollTo({top:0,behavior:'smooth'})});
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){var o=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');o.unobserve(x.target)}})},{threshold:.08});
document.querySelectorAll('main>section,.wv+section').forEach(function(e){if(e.getBoundingClientRect().top>innerHeight){e.classList.add('rv');o.observe(e)}})}
if(document.fonts&&document.fonts.load){document.fonts.load("1em 'Material Symbols Outlined'","home").then(function(f){if(f&&f.length)document.documentElement.classList.add('ms-ok')}).catch(function(){})}
var f=document.getElementById('cf');
if(f){f.addEventListener('submit',function(ev){ev.preventDefault();
var s=document.getElementById('cs'),b=f.querySelector('button'),em=f.dataset.email||'';
function fail(msg){s.className='err';msg=msg||'Something went wrong';if(!/[.!?]$/.test(msg))msg+='.';s.textContent=msg+' Please email me directly';
if(em){s.appendChild(document.createTextNode(' at '));var a=document.createElement('a');a.href='mailto:'+em;a.textContent=em;s.appendChild(a)}s.appendChild(document.createTextNode('.'))}
b.disabled=true;s.className='';s.textContent='Sending…';
fetch(f.action,{method:'POST',body:new FormData(f),headers:{Accept:'application/json'}}).then(function(r){
if(r.ok){s.className='ok';s.textContent='Thank you — your message has been sent. I’ll get back to you soon.';f.reset();return}
return r.json().catch(function(){return {}}).then(function(d){fail(d&&d.errors&&d.errors[0]&&d.errors[0].message)})
}).catch(function(){fail('Could not reach the form service.')}).then(function(){b.disabled=false})})}
(function(){var w=document.querySelector('.tlw'),g=w&&w.querySelector('.gh');if(!g)return;var im=g.firstElementChild,rm=matchMedia('(prefers-reduced-motion: reduce)').matches,cur=0,tgt=0,rot=0,last=0,run=false;
function calc(){var r=w.getBoundingClientRect(),max=Math.max(0,r.height-g.offsetHeight-8);tgt=Math.min(max,Math.max(0,innerHeight*.5-r.top));}
function step(){var d=tgt-cur;cur=rm?tgt:cur+d*.14;g.style.transform='translate3d(0,'+cur.toFixed(1)+'px,0)';
if(!rm){var vel=cur-last;last=cur;rot+=((Math.max(-16,Math.min(16,vel*-1.2)))-rot)*.2;im.style.transform='rotate('+rot.toFixed(1)+'deg)'}
if(Math.abs(d)>.3||Math.abs(rot)>.3){requestAnimationFrame(step)}else{run=false;im.style.transform='';}}
function go(){calc();if(!run){run=true;requestAnimationFrame(step)}}
addEventListener('scroll',go,{passive:true});addEventListener('resize',go);addEventListener('load',go);go();})();

