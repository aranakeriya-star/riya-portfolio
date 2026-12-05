var b=document.getElementById('mb'),n=document.getElementById('nav'),t=document.getElementById('top');
b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o)});
addEventListener('scroll',function(){t.classList.toggle('on',scrollY>360)},{passive:true});
t.addEventListener('click',function(){scrollTo({top:0,behavior:'smooth'})});
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){var o=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');o.unobserve(x.target)}})},{threshold:.08});
document.querySelectorAll('main>section,.wv+section').forEach(function(e){if(e.getBoundingClientRect().top>innerHeight){e.classList.add('rv');o.observe(e)}})}
if(document.fonts&&document.fonts.load){document.fonts.load("1em 'Material Symbols Outlined'","home").then(function(f){if(f&&f.length)document.documentElement.classList.add('ms-ok')}).catch(function(){})}
