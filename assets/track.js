/* NPS Survey CX OS site measurement: GA4 + Google Ads conversions (AW-16644486069). */
(function(){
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
  g("config",A);
  var L={trial:"LBMFCMae7MEdELXn2oA-",demo:"_Yo_CMme7MEdELXn2oA-",lead:"6nIjCMye7MEdELXn2oA-"},V={trial:40,demo:60,lead:80},done={};
  function conv(k){if(done[k])return;done[k]=1;try{g("event","conversion",{send_to:A+"/"+L[k],value:V[k],currency:"USD"})}catch(e){}}
  window.npsConv=conv;
  window.gtag=function(){try{if(arguments[0]==="event"&&arguments[1]==="generate_lead")conv("lead")}catch(e){}return g.apply(this,arguments)};
  document.addEventListener("click",function(e){
    var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var h=a.href||"";
    if(/appexchange\.salesforce\.com/.test(h))conv("trial");
    else if(/calendly\.com/.test(h))conv("demo");
  },true);
})();
