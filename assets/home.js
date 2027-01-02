/* Home page: the follow-up dial, the jump link and the film. Runs after each route change. */
(function(){
var S=[['He answers',3,'A customer gives you a 3','\u201cWe were charged twice this month and our IT team had to chase it.\u201d','The survey went out when his case closed. The answer is on his record.'],
['It gets an owner',3,'Priya owns it, due today','A follow-up opens by itself, on the account and the case. Nobody has to notice it first.','Anything from 0 to 6 opens one.'],
['Someone calls',3,'Priya calls, then fixes the bill','Iris has the history and a draft reply ready. Priya reads it, changes it and sends it.','What was said and done stays on the record.'],
['You ask again',9,'A week later he gives you a 9','The same customer, asked again after the fix. That is how you know it worked.','Loop closed.']];
var $=function(i){return document.getElementById('pn-'+i)},ang=function(s){return -112+s*22.4},calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
var pt=function(a){var t=(a-90)*Math.PI/180;return (200+158*Math.cos(t)).toFixed(1)+' '+(200+158*Math.sin(t)).toFixed(1)};
var ev=function(n,o){try{gtag('event',n,o||{place:'home'})}catch(e){}};
window.cineInit=function(){
 if(!$('steps'))return;
 var arc=function(i,a,b){$(i).setAttribute('d','M'+pt(a)+' A158 158 0 '+(b-a>180?1:0)+' 1 '+pt(b))};arc('a1',-112,ang(6.4));arc('a2',ang(6.5),ang(8.4));arc('a3',ang(8.5),112);
 var box=$('steps');box.innerHTML=S.map(function(s,i){return '<button role="tab" type="button" id="pn-st'+i+'">'+s[0]+'</button>'}).join('');
 var bs=[].slice.call(box.children),show=function(i){var s=S[i];$('nd').style.transform='rotate('+ang(s[1])+'deg)';$('num').textContent=s[1];$('say').innerHTML='<h3>'+s[2]+'</h3><p>'+s[3]+'</p><small>'+s[4]+'</small>';bs.forEach(function(b,j){b.setAttribute('aria-selected',j===i);b.tabIndex=j===i?0:-1})};
 box.onclick=function(e){var i=bs.indexOf(e.target);if(i>=0){show(i);ev('loop_step',{step:i+1})}};
 box.onkeydown=function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){var i=(bs.indexOf(document.activeElement)+d+4)%4;show(i);bs[i].focus()}};show(0);
 document.querySelector('[data-pn-loop]').onclick=function(e){e.preventDefault();ev('story_jump');$('loop').scrollIntoView({behavior:calm?'auto':'smooth'})};
 $('play').onclick=function(){var v=$('vid'),big=screen.width*(devicePixelRatio||1)>=3200&&innerWidth>1200;v.src='/files/video/nps-survey-cx-os-60s-16x9-'+(big?'4k':'1080p')+'.mp4';v.controls=true;this.remove();v.play().catch(function(){});v.focus();ev('film_play')};
};
window.cineInit();
})();
