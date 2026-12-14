/* NPS Survey CX OS site measurement: GA4 + Google Ads conversions (AW-16644486069). */
(function(){
  if(window.__npsTrack)return;window.__npsTrack=1;
  /* Apollo website visitor tracking: company-level only (owner approved Dec 12, 2026). */
  (function(){var n=Math.random().toString(36).substring(7),o=document.createElement("script");o.src="https://assets.apollo.io/micro/website-tracker/tracker.iife.js?nocache="+n;o.async=!0;o.defer=!0;o.onload=function(){window.trackingFunctions.onLoad({appId:"6b08ccc95db3d9000c24410a"})};document.head.appendChild(o)})();
  var A="AW-16644486069",G="G-BF2FDR6KMM";
  window.dataLayer=window.dataLayer||[];
  if(typeof window.gtag!=="function"){
    window.gtag=function(){window.dataLayer.push(arguments)};
    window.gtag("js",new Date());
    window.gtag("config",G,{linker:{domains:["saleshub.info","npssurveys.com"]}});
    var s=document.createElement("script");s.async=true;s.src="https://www.googletagmanager.com/gtag/js?id="+G;
    (document.head||document.documentElement).appendChild(s);
  }
  var g=window.gtag;
  /* First- and last-touch attribution: kept for 90 days so a lead form or trial click
     carries the ad/post that first brought the visitor, even after browsing other pages. */
  var K="nps_attr",KEYS=["utm_source","utm_medium","utm_campaign","utm_content","utm_term","gclid","fbclid","li_fat_id","msclkid"];
  function load(){try{var o=JSON.parse(localStorage.getItem(K)||"null");if(o&&o.t&&Date.now()-o.t<7776e6)return o}catch(e){}return null}
  function save(o){try{localStorage.setItem(K,JSON.stringify(o))}catch(e){}}
  (function(){var q;try{q=new URLSearchParams(location.search)}catch(e){return}
    var hit={},any=false;KEYS.forEach(function(k){var v=q.get(k);if(v){hit[k]=v.slice(0,120);any=true}});
    var ref="";try{ref=document.referrer&&new URL(document.referrer).hostname!==location.hostname?document.referrer:""}catch(e){}
    var o=load();
    if(!o){o={t:Date.now(),first:any?hit:(ref?{referrer:ref.slice(0,160)}:{source:"direct"}),landing:location.pathname}}
    if(any)o.last=hit;else if(ref)o.last={referrer:ref.slice(0,160)};
    o.pages=(o.pages||0)+1;save(o)})();
  function fmt(h){if(!h)return"";return Object.keys(h).map(function(k){return k+"="+h[k]}).join(", ")}
  window.npsAttrText=function(){var o=load();if(!o)return"";return "First touch: "+fmt(o.first)+" (landed on "+o.landing+")"+(o.last?"\nLast touch: "+fmt(o.last):"")+"\nPages viewed: "+o.pages};
  /* Enhanced conversions (Google tag, turned on in Google Ads Dec 13, 2026): pass the lead's
     email as user_data. Google hashes it before sending. Kept for the session so the
     thanks.html conversion (after the Salesforce Web-to-Lead redirect) carries it too. */
  function ud(em){em=(em||"").trim().toLowerCase();if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))return;try{g("set","user_data",{email:em})}catch(e){}}
  try{ud(sessionStorage.getItem("nps_ud"))}catch(e){}
  document.addEventListener("submit",function(e){
    var f=e.target;if(!f||!f.action||!/webto\.salesforce\.com/.test(f.action))return;
    var em=f.querySelector('[name="email"]');if(em&&em.value){ud(em.value);try{sessionStorage.setItem("nps_ud",em.value.trim().toLowerCase())}catch(e){}}
    var d=f.querySelector('[name="description"]');if(!d)return;var a=window.npsAttrText();
    if(a&&d.value.indexOf("First touch:")<0)d.value=(d.value?d.value+"\n":"")+a;
  },true);

  /* Meta Pixel: dataset "SalesHub Web - npssurveys.com and CX360". */
  var P="2355681081878417";
  if(!window.fbq){(function(f,b,e,v,n,t,s){n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)})(window,document,"script","https://connect.facebook.net/en_US/fbevents.js");
    window.fbq("init",P);window.fbq("track","PageView");}
  var MF={trial:"StartTrial",demo:"Schedule",lead:"Lead"};
  function meta(k){try{window.fbq("track",MF[k],{value:V[k],currency:"USD",content_name:"NPS Survey CX OS"})}catch(e){}}

  g("config",A);
  var L={trial:"LBMFCMae7MEdELXn2oA-",demo:"_Yo_CMme7MEdELXn2oA-",lead:"6nIjCMye7MEdELXn2oA-"},V={trial:40,demo:60,lead:80},done={};
  function conv(k){if(done[k])return;done[k]=1;try{g("event","conversion",{send_to:A+"/"+L[k],value:V[k],currency:"USD"})}catch(e){}meta(k)}
  window.npsConv=conv;
  window.gtag=function(){try{if(arguments[0]==="event"&&arguments[1]==="generate_lead")conv("lead")}catch(e){}return g.apply(this,arguments)};
  document.addEventListener("click",function(e){
    var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var h=a.href||"";
    if(/appexchange\.salesforce\.com/.test(h))conv("trial");
    else if(/calendly\.com/.test(h))conv("demo");
  },true);
})();
