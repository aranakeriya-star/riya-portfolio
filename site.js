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

/* Ringing ghungroos scattered down every page: click / tap / press Enter to ring */
(function(){
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var box=document.createElement('div');box.id='gdeco';box.setAttribute('aria-label','Decorative ghungroos');document.body.appendChild(box);
var AC=window.AudioContext||window.webkitAudioContext,ctx=null;
function ring(seed){
 if(!AC)return;try{ctx=ctx||new AC();if(ctx.state==='suspended')ctx.resume();}catch(e){return}
 var base=2300+seed*700,t0=ctx.currentTime+.01,n=7+Math.floor(Math.random()*4);
 var master=ctx.createGain();master.gain.value=.16;master.connect(ctx.destination);
 for(var k=0;k<n;k++){
  var t=t0+k*.045+Math.random()*.03,vol=Math.max(.15,1-k*.09);
  [1,2.41,3.93,5.8].forEach(function(m,i){
   var o=ctx.createOscillator(),g=ctx.createGain();o.type='sine';
   o.frequency.value=base*m*(1+(Math.random()-.5)*.04);
   var peak=vol*[.55,.35,.22,.12][i],dur=.55-.07*i;
   g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(peak,t+.004);g.gain.exponentialRampToValueAtTime(.0001,t+dur);
   o.connect(g);g.connect(master);o.start(t);o.stop(t+dur+.05);
  });
 }
}
function make(i,x,y,w){
 var b=document.createElement('button');b.type='button';b.className='gd';b.setAttribute('aria-label','Ring the ghungroo');b.title='Ring me';
 b.style.cssText='left:'+x+';top:'+y+'px;width:'+w+'px;--d:'+(i*.7).toFixed(1)+'s;--s:'+(Math.random()*.4+.8).toFixed(2);
 var im=new Image();im.src='/img/ghungroo.png';im.alt='';im.draggable=false;b.appendChild(im);
 var seed=Math.random();
 b.addEventListener('click',function(){
  ring(seed);b.classList.remove('ringing');void b.offsetWidth;b.classList.add('ringing');
  if(navigator.vibrate){try{navigator.vibrate([18,30,14])}catch(e){}}
 });
 b.addEventListener('animationend',function(e){if(e.animationName==='gdring')b.classList.remove('ringing')});
 return b;
}
function layout(){
 box.innerHTML='';var H=document.documentElement.scrollHeight,W=innerWidth,small=W<760;
 box.style.height=H+'px';
 var gap=small?1100:850,w=small?26:56,count=Math.min(9,Math.floor((H-300)/gap)),i=0;
 for(var y=260;i<count;y+=gap,i++){
  var left=i%2===0,jit=((i*37)%60);
  var x=left?(small?'0px':'calc(max(10px,(100% - 1120px)/2 - 70px))'):(small?'calc(100% - '+(w+8)+'px)':'calc(min(100% - '+(w+10)+'px,(100% + 1120px)/2 + 24px))');
  box.appendChild(make(i,x,y+jit,w));
 }
}
var t;function later(){clearTimeout(t);t=setTimeout(layout,200)}
layout();addEventListener('load',layout);addEventListener('resize',later);
if(window.ResizeObserver)new ResizeObserver(later).observe(document.body);
})();
