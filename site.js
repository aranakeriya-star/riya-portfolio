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


/* progress bar */
(function(){var b=document.getElementById('sp');if(!b)return;function u(){var h=document.documentElement.scrollHeight-innerHeight;b.style.transform='scaleX('+(h>0?Math.min(1,scrollY/h):0)+')'}addEventListener('scroll',u,{passive:true});addEventListener('resize',u);u()})();
/* stagger children */
document.querySelectorAll('.g2,.g3,.g4').forEach(function(g){Array.prototype.forEach.call(g.children,function(c,i){c.style.setProperty('--i',i)})});
/* count-up numbers */
(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
var els=document.querySelectorAll('.stat,.idc small,.idc b');var io=new IntersectionObserver(function(es){es.forEach(function(x){if(!x.isIntersecting)return;io.unobserve(x.target);run(x.target)})},{threshold:.4});
function run(el){var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n,list=[];while(n=w.nextNode())list.push(n);
list.forEach(function(t){var m=t.nodeValue.match(/\d[\d,]*(\.\d+)?/);if(!m)return;var full=t.nodeValue,num=parseFloat(m[0].replace(/,/g,'')),dec=(m[1]||'').length,idx=m.index,pre=full.slice(0,idx),post=full.slice(idx+m[0].length),st=null;
function f(ts){if(!st)st=ts;var p=Math.min(1,(ts-st)/1100),e=1-Math.pow(1-p,3),v=num*e;t.nodeValue=pre+(dec?v.toFixed(dec):Math.round(v).toLocaleString('en-IN').replace(/,/g,m[0].indexOf(',')>-1?',':''))+post;if(p<1)requestAnimationFrame(f);else t.nodeValue=full}
t.nodeValue=pre+'0'+post;requestAnimationFrame(f)})}
els.forEach(function(e){io.observe(e)})})();
/* hero parallax */
(function(){var h=document.querySelector('.hero');if(!h||matchMedia('(prefers-reduced-motion: reduce)').matches||matchMedia('(hover: none)').matches)return;
var c=h.querySelector('.collage');if(!c)return;var kids=[].slice.call(c.children),depth=[6,-14,-22,-18];
h.addEventListener('mousemove',function(e){var r=h.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;
kids.forEach(function(k,i){var d=depth[i]||-10;k.style.translate=(x*d).toFixed(1)+'px '+(y*d).toFixed(1)+'px'})});
h.addEventListener('mouseleave',function(){kids.forEach(function(k){k.style.translate='0 0'})})})();
/* stage-curtain opening after the cover page */
(function(){var f=false;try{f=sessionStorage.getItem('curtain')==='1';sessionStorage.removeItem('curtain')}catch(x){}
if(!f||matchMedia('(prefers-reduced-motion: reduce)').matches||!document.querySelector('.hero'))return;
['cl','cr'].forEach(function(c){var d=document.createElement('div');d.className='cur '+c;d.setAttribute('aria-hidden','true');document.body.appendChild(d)});
document.body.classList.add('open-c');requestAnimationFrame(function(){requestAnimationFrame(function(){document.body.classList.add('go');setTimeout(function(){document.querySelectorAll('.cur').forEach(function(e){e.remove()});document.body.classList.remove('open-c','go')},1100)})})})();
