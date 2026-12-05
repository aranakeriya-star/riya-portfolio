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
