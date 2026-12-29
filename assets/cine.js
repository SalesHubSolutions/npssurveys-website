/* Homepage opening: scroll story, film and review. Runs after each route change; cleans up after itself. */
(function(){
var stop=null;
window.cineInit=function(){
 if(stop){stop();stop=null}
 var root=document.getElementById('cine');if(!root)return;
 var $=function(i){return document.getElementById('cn-'+i)},calm=matchMedia('(prefers-reduced-motion:reduce)').matches,clamp=function(v){return Math.min(1,Math.max(0,v))};
 var q=$('q');if(!q.children.length)q.innerHTML=q.textContent.split(' ').map(function(w){return '<span>'+w+'</span>'}).join(' ');
 var words=[].slice.call(q.children),story=$('story'),li=[].slice.call($('steps').children),arc=$('arc'),dot=$('dot'),scr=$('scr'),iris=$('iris'),loop=$('loop'),now=-1,busy=0;
 if(calm){loop.classList.add('cn-nine');words.forEach(function(w){w.classList.add('cn-l')})}
 else{
  root.classList.add('cn-js');
  var run=function(){busy=0;if(!root.isConnected)return;var H=innerHeight,y=scrollY;
   if(innerWidth>860){if(y<H*1.3)iris.style.transform='translateY('+y*.12+'px)'}else iris.style.transform='';
   var r=story.getBoundingClientRect(),p=clamp(-r.top/(r.height-H)),n=Math.min(4,Math.floor(p*5));
   arc.style.strokeDasharray=clamp(.1+p*1.1)+' 2';dot.style.transform='scale('+(n===4?1:0)+')';
   if(n!==now){now=n;li.forEach(function(e,i){e.classList.toggle('cn-on',i===n);e.classList.toggle('cn-up',i<n)});loop.classList.toggle('cn-nine',n===4)}
   scr.style.setProperty('--z',(.88+.12*clamp((H-scr.getBoundingClientRect().top)/(H*.75))).toFixed(4));
   var k=clamp((H*.85-q.getBoundingClientRect().top)/(H*.5))*words.length;words.forEach(function(w,i){w.classList.toggle('cn-l',i<k)})};
  var ask=function(){if(!busy){busy=1;requestAnimationFrame(run)}};
  addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);run();
  stop=function(){removeEventListener('scroll',ask);removeEventListener('resize',ask)};
 }
 var ev=function(n){try{gtag('event',n,{place:'home_opening'})}catch(e){}};
 root.querySelector('[data-cn-story]').onclick=function(e){e.preventDefault();ev('story_jump');story.scrollIntoView({behavior:calm?'auto':'smooth'})};
 $('play').onclick=function(){var v=$('vid'),big=screen.width*(devicePixelRatio||1)>=3200&&innerWidth>1200;
  v.src='/files/video/nps-survey-cx-os-60s-16x9-'+(big?'4k':'1080p')+'.mp4';v.controls=true;this.remove();v.play().catch(function(){});v.focus();ev('film_play')};
};
if(document.getElementById('cine'))cineInit();
})();
