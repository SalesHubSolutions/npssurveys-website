#!/usr/bin/env python3
"""Build the Help Center: /help/, /help/<slug>/ and /help/search-index.json.
Content lives in tools/help_content.py. Run from the repo root:  python3 tools/build_help.py
Brand: Klein Blue #002FA7 and its shades, IBM Plex Serif headlines / Plex Sans text,
Signal Yellow only on the main call to action (the AppExchange trial button)."""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from help_content import TOPICS, ARTICLES, GUIDES, VIDEOS, POPULAR, APPX

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEADER = open(os.path.join(ROOT, "tools/site_header.html")).read()
FOOTER = open(os.path.join(ROOT, "tools/site_footer.html")).read()
BY = {a["slug"]: a for a in ARTICLES}
TOPIC = {t[0]: t for t in TOPICS}
esc = html.escape

def appx(content):
    return f"{APPX}&utm_source=npssurveys.com&utm_medium=help_center&utm_campaign=help&utm_content={content}"

CSS = """
:root{--k:#002FA7;--k7:#00227A;--k9:#071338;--k2:#C7D5FF;--k1:#DCE6FF;--k05:#F4F7FF;--ink:#0F1A3D;--soft:#3B4877;--mut:#5A6787;--line:#DCE3F5;--good:#267A72;--y:#FFD60A}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:#fff;color:var(--ink);font-family:"IBM Plex Sans",system-ui,-apple-system,"Segoe UI",sans-serif;font-size:18px;line-height:1.5;-webkit-font-smoothing:antialiased}
a{color:var(--k)}img{max-width:100%}
.hw{max-width:1120px;margin:0 auto;padding:0 20px}
h1,h2,h3{font-family:"IBM Plex Serif",Georgia,serif;font-weight:600;letter-spacing:-.01em;color:var(--ink)}
.kick{font-size:14px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--k2);margin:0}
/* hero + search */
.hh{color:#fff;padding:64px 0 76px;position:relative;overflow:hidden;isolation:isolate;background:radial-gradient(900px 600px at 85% -10%,rgba(61,107,240,.55),transparent 60%),radial-gradient(700px 500px at -10% 110%,rgba(4,11,38,.6),transparent 60%),linear-gradient(135deg,#00227A 0%,#002FA7 55%,#0A3BC2 100%)}
.hh::before{content:"";position:absolute;z-index:-1;right:-180px;top:-200px;width:720px;height:720px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'%3E%3Ccircle cx='100' cy='100' r='80' fill='none' stroke='%23ffffff' stroke-width='22' stroke-dasharray='442 61' transform='rotate(111.7 100 100)'/%3E%3Ccircle cx='100' cy='180' r='11' fill='%23ffffff'/%3E%3C/svg%3E") center/contain no-repeat;opacity:.07}
.hh::after{content:"";position:absolute;z-index:-1;right:220px;bottom:-260px;width:440px;height:440px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'%3E%3Ccircle cx='100' cy='100' r='80' fill='none' stroke='%233D6BF0' stroke-width='22' stroke-dasharray='442 61' transform='rotate(111.7 100 100)'/%3E%3Ccircle cx='100' cy='180' r='11' fill='%233D6BF0'/%3E%3C/svg%3E") center/contain no-repeat;opacity:.35}
.hh .dots{position:absolute;inset:0;z-index:-1;background:radial-gradient(rgba(255,255,255,.14) 1px,transparent 1.4px) 0 0/22px 22px;-webkit-mask:linear-gradient(100deg,transparent 35%,#000 100%);mask:linear-gradient(100deg,transparent 35%,#000 100%)}
.hh.photo{background:linear-gradient(100deg,rgba(0,34,122,.98) 0%,rgba(0,47,167,.93) 45%,rgba(0,47,167,.55) 100%),url('/brand/photos/people-ai/people-20.jpg') 70% 30%/cover no-repeat}
.hh.photo::after{right:-120px;bottom:-300px;opacity:.25}
@media(max-width:640px){.hh::before{width:420px;height:420px;right:-200px;top:-120px}.hh::after{display:none}.hh.photo{background:linear-gradient(180deg,rgba(0,34,122,.96),rgba(0,47,167,.9)),url('/brand/photos/people-ai/people-20.jpg') center/cover}}
.hh h1{color:#fff;font-size:clamp(36px,5.4vw,60px);line-height:1.05;margin:10px 0 12px}
.hh p.lead{color:#D6E2FF;font-size:19px;margin:0 0 28px;max-width:60ch}
.hh.sm{padding:40px 0 44px}.hh.sm h1{font-size:clamp(28px,4.2vw,42px);max-width:22ch}
.crumb{font-size:14px;color:#C9D5F2;margin:0}.crumb a{color:#fff;text-decoration:none}.crumb a:hover{text-decoration:underline}
.sx{position:relative;max-width:720px;z-index:3}
.sx input{width:100%;font:inherit;font-size:19px;padding:18px 110px 18px 56px;border-radius:14px;border:0;color:var(--ink);background:#fff;box-shadow:0 18px 40px rgba(4,11,38,.28)}
.sx input:focus{outline:3px solid var(--k2);outline-offset:2px}
.sx .ic{position:absolute;left:20px;top:50%;transform:translateY(-50%);width:22px;height:22px;color:var(--mut)}
.sx input::-webkit-search-cancel-button{display:none}.sx input:not(:placeholder-shown)~kbd{display:none}
.sx kbd{position:absolute;right:16px;top:50%;transform:translateY(-50%);font:600 13px "IBM Plex Sans";color:var(--mut);border:1px solid var(--line);border-radius:6px;padding:3px 8px;background:var(--k05)}
.hh.sm .sx input{font-size:17px;padding:14px 16px 14px 50px}.hh.sm .sx kbd{display:none}
.res{position:absolute;left:0;right:0;top:calc(100% + 8px);background:#fff;border-radius:14px;box-shadow:0 24px 60px rgba(4,11,38,.3);overflow:hidden;max-height:min(70vh,520px);overflow-y:auto}
.res a{display:block;padding:14px 18px;text-decoration:none;color:var(--ink);border-top:1px solid var(--line)}
.res a:first-child{border-top:0}.res a:hover,.res a.on{background:var(--k05)}
.res b{display:block;font-weight:600}.res span{display:block;font-size:15px;color:var(--mut);margin-top:2px}
.res i{font-style:normal;font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--k)}
.res .none{padding:18px;color:var(--soft);font-size:16px}.res .none a{display:inline;padding:0;border:0}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.chips a{color:#fff;text-decoration:none;font-size:15px;border:1px solid rgba(255,255,255,.3);border-radius:99px;padding:6px 14px;background:rgba(255,255,255,.08)}
.chips a:hover{background:rgba(255,255,255,.18)}
/* sections */
.sec{padding:64px 0;position:relative}.sec.t{background:radial-gradient(700px 420px at 100% 0,rgba(61,107,240,.10),transparent 70%),radial-gradient(600px 400px at 0 100%,rgba(0,47,167,.07),transparent 70%),linear-gradient(180deg,#F4F7FF,#EEF3FF)}
.sec h2{font-size:clamp(28px,3.4vw,40px);margin:0 0 6px}.sec .sub{color:var(--mut);margin:0 0 28px}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fill,minmax(300px,1fr))}
.card{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;gap:8px;transition:transform .18s,box-shadow .18s,border-color .18s}
a.card:hover{transform:translateY(-3px);box-shadow:0 16px 36px rgba(0,47,167,.12);border-color:var(--k2)}
.card h3{font-size:22px;margin:0;line-height:1.25}.card p{margin:0;color:var(--soft);font-size:16px}
.card .tag{font-size:12px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:var(--k)}
.card .more{margin-top:auto;padding-top:6px;font-weight:600;color:var(--k);font-size:15px}
.ti{width:44px;height:44px;border-radius:12px;background:var(--k);display:grid;place-items:center}.ti svg{width:22px;height:22px;stroke:#fff;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.tl{list-style:none;margin:6px 0 0;padding:0}.tl li{border-top:1px solid var(--line)}.tl a{display:block;padding:9px 0;text-decoration:none;font-size:16px;color:var(--ink)}.tl a:hover{color:var(--k)}
.fix{flex-direction:row;align-items:flex-start;gap:14px}.fix .n{flex:none;width:36px;height:36px;border-radius:50%;background:var(--k1);color:var(--k);font:600 16px "IBM Plex Sans";display:grid;place-items:center}
.vid{padding:0;overflow:hidden}.vid img{aspect-ratio:16/9;object-fit:cover;display:block;width:100%;background:var(--k9)}.vid div{padding:18px 22px 22px}
.play{position:relative}.play::after{content:"";position:absolute;inset:0;margin:auto;width:64px;height:64px;border-radius:50%;background:rgba(255,255,255,.95) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M9 6l9 6-9 6z' fill='%23002FA7'/%3E%3C/svg%3E") center/30px no-repeat;box-shadow:0 10px 30px rgba(4,11,38,.35)}
.rel{display:flex;align-items:center;gap:16px;flex-wrap:wrap;background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 24px}
.rel .v{font:600 22px "IBM Plex Serif"}.rel .pill{background:var(--k);color:#fff;border-radius:99px;font-size:13px;font-weight:600;padding:3px 12px}
.rel p{margin:0;color:var(--soft);flex:1 1 320px;font-size:16px}
/* contact + CTA */
.human{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);border-radius:24px;overflow:hidden;background:#fff;border:1px solid var(--line);box-shadow:0 18px 44px rgba(0,47,167,.10);margin-bottom:8px}
.human .ph{min-height:320px;background:linear-gradient(0deg,rgba(0,34,122,.35),transparent 50%),url('/brand/photos/people-ai/people-18.jpg') center/cover}
.human .tx{padding:40px}.human h2{margin:0 0 8px}.human p{color:var(--soft);margin:0 0 18px}
@media(max-width:800px){.human{grid-template-columns:1fr}.human .ph{min-height:220px}.human .tx{padding:28px}}
.help{margin-top:24px;display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}
.help a{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px;text-decoration:none;color:var(--ink)}
.help a:hover{border-color:var(--k2)}.help b{display:block;font-size:17px}.help span{font-size:15px;color:var(--mut)}
.cta{position:relative;overflow:hidden;isolation:isolate;background:radial-gradient(600px 400px at 100% 0,rgba(61,107,240,.45),transparent 65%),linear-gradient(135deg,#040B26,#071338 60%,#00227A);color:#fff;border-radius:24px;padding:44px;display:flex;gap:24px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin-top:40px}
.cta::before{content:"";position:absolute;z-index:-1;right:-90px;top:-110px;width:380px;height:380px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'%3E%3Ccircle cx='100' cy='100' r='80' fill='none' stroke='%23ffffff' stroke-width='22' stroke-dasharray='442 61' transform='rotate(111.7 100 100)'/%3E%3Ccircle cx='100' cy='180' r='11' fill='%23ffffff'/%3E%3C/svg%3E") center/contain no-repeat;opacity:.08}
.cta h2{color:#fff;margin:0 0 6px;font-size:clamp(26px,3vw,34px)}.cta p{margin:0;color:#C9D6FF;max-width:52ch}
.btn{display:inline-flex;align-items:center;font-weight:600;font-size:17px;border-radius:12px;padding:15px 24px;text-decoration:none}
.btn.y{background:var(--y);color:var(--ink)}.btn.w{border:2px solid #fff;color:#fff}.btn.b{border:2px solid var(--k);color:var(--k)}
.btn:focus-visible{outline:3px solid #fff;outline-offset:3px}
.cta .bs{display:flex;gap:12px;flex-wrap:wrap}
/* article */
.meta{margin-top:14px;font-size:14px;color:#C9D5F2;display:flex;gap:16px;flex-wrap:wrap}
.art{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:56px;padding:48px 0 24px}
@media(max-width:900px){.art{grid-template-columns:1fr;gap:8px}.toc{position:static}.toc h4,.toc>a{display:none}}
.body h2{font-size:28px;margin:36px 0 10px;scroll-margin-top:20px}.body h2:first-child{margin-top:0}
.body p,.body li{color:var(--soft);line-height:1.65}.body b{color:var(--ink)}
.steps{counter-reset:s;list-style:none;padding:0;margin:14px 0}
.steps li{counter-increment:s;position:relative;padding:4px 0 14px 50px}
.steps li::before{content:counter(s);position:absolute;left:0;top:2px;width:34px;height:34px;border-radius:50%;background:var(--k);color:#fff;font:600 16px "IBM Plex Sans";display:grid;place-items:center}
.checks{list-style:none;padding:0}.checks li{position:relative;padding:4px 0 8px 34px}
.checks li::before{content:"";position:absolute;left:0;top:8px;width:20px;height:20px;border-radius:50%;background:var(--good) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M6 12l4 4 8-8' stroke='white' stroke-width='3' fill='none'/%3E%3C/svg%3E") center/14px no-repeat}
.sym{background:var(--k05);border:1px solid var(--line);border-radius:16px;padding:18px 22px;margin:0 0 8px}.sym b{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--k)}.sym p{margin:4px 0 0;color:var(--ink);font-size:18px}
.ok{border-left:4px solid var(--good);background:#F1F8F7;border-radius:0 14px 14px 0;padding:16px 20px;margin:24px 0}.ok b{color:var(--good)}.ok p{margin:4px 0 0}
.shot{margin:28px 0;border-radius:16px;overflow:hidden;border:1px solid var(--line);box-shadow:0 16px 40px rgba(0,47,167,.10)}.shot img{display:block;width:100%;height:auto}
.body table{width:100%;border-collapse:collapse;font-size:16px}.body th,.body td{border:1px solid var(--line);padding:10px 12px;text-align:left}.body th{background:var(--k05)}.tw{overflow-x:auto}
.toc{position:sticky;top:20px;align-self:start}.toc h4{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--mut);margin:0 0 10px}
.toc a{display:block;text-decoration:none;color:var(--soft);font-size:15px;padding:6px 0 6px 14px;border-left:2px solid var(--line)}.toc a:hover{color:var(--k);border-color:var(--k)}
.side a{display:inline;border:0;padding:0;color:var(--k)}.side{margin-top:24px;background:var(--k05);border-radius:16px;padding:18px;font-size:15px}.side b{display:block;margin-bottom:4px}.side a{font-weight:600}
.fb{margin:40px 0 0;padding:22px 24px;border:1px solid var(--line);border-radius:16px;display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.fb b{font-size:17px;margin-right:auto}.fb button{font-family:"IBM Plex Sans",sans-serif!important;font-weight:600;font-size:15px;border:2px solid var(--k);color:var(--k);background:#fff;border-radius:10px;padding:8px 18px;cursor:pointer}.fb button:hover{background:var(--k05)}
.fb .msg{flex-basis:100%;color:var(--soft);font-size:16px;margin:0}
.rl{padding:8px 0 56px}
@media(max-width:640px){.hh{padding:40px 0 48px}.sec{padding:44px 0}.cta{padding:28px}.sx input{padding-right:16px}.sx kbd{display:none}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

SEARCH_ICON = '<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'

def searchbox(big=True):
    return f'''<div class="sx" role="search">{SEARCH_ICON}<label for="hq" class="vh" style="position:absolute;left:-9999px">Search help</label>
<input id="hq" type="search" autocomplete="off" placeholder="{'Describe the problem, e.g. survey link not opening' if big else 'Search help'}" aria-controls="hres" aria-expanded="false">
<kbd>/</kbd><div id="hres" class="res" role="listbox" hidden></div></div>'''

SEARCH_JS = r"""<script>
(function(){var q=document.getElementById('hq'),r=document.getElementById('hres'),idx=null,sel=-1;
function load(){if(idx)return Promise.resolve(idx);return fetch('/help/search-index.json').then(function(x){return x.json()}).then(function(d){idx=d;return d})}
function norm(s){return (s||'').toLowerCase().replace(/[^a-z0-9.\s]/g,' ')}
var syn={broken:'not',error:'fail',email:'emails',dashboard:'dashboards',login:'access',see:'visible',user:'access',price:'plans',cost:'plans',buy:'plans',expire:'trial'};
function stem(w){return w.length>4?w.replace(/(ing|ed|es|s)$/,''):w}
function score(it,ws){ws=ws.map(stem);var t=norm(it.t),s=norm(it.s),k=norm(it.k),b=norm(it.b),n=0,hit=0;ws.forEach(function(w){var w2=syn[w],h=0;
[[t,8],[k,5],[s,3],[b,1]].forEach(function(p){if(p[0].indexOf(w)>-1||(w2&&p[0].indexOf(w2)>-1)){n+=p[1];h=1}});hit+=h});
if(hit<Math.max(1,Math.ceil(ws.length*.6)))return 0;return n+(it.y==='Fix'?1:0)}
function esc(s){return s.replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function run(){var v=q.value.trim();if(v.length<2){r.hidden=true;q.setAttribute('aria-expanded','false');return}
load().then(function(d){var ws=norm(v).split(/\s+/).filter(function(w){return w.length>1&&['the','my','is','a','an','to','in','of','and','for','how','do','i','it','on','not'].indexOf(w)<0});
if(!ws.length)ws=norm(v).split(/\s+/);var out=d.map(function(it){return[score(it,ws),it]}).filter(function(x){return x[0]>0}).sort(function(a,b){return b[0]-a[0]}).slice(0,8);sel=-1;
r.innerHTML=out.length?out.map(function(x){var it=x[1];return '<a role="option" href="'+it.u+'"><i>'+esc(it.y)+'</i><b>'+esc(it.t)+'</b><span>'+esc(it.s)+'</span></a>'}).join(''):
'<div class="none">No answer yet for “'+esc(v)+'”. <a href="mailto:support@saleshub.info?subject='+encodeURIComponent('Help: '+v)+'">Email support</a> or call <a href="tel:+18337332468">1 (833) 733-2468</a>.</div>';
r.hidden=false;q.setAttribute('aria-expanded','true');if(window.gtag)gtag('event','search',{search_term:v,results:out.length})})}
var tm;q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(run,120)});q.addEventListener('focus',function(){load();if(q.value.trim().length>1)run()});
q.addEventListener('keydown',function(e){var a=r.querySelectorAll('a[role=option]');if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();if(!a.length)return;sel=(sel+(e.key==='ArrowDown'?1:-1)+a.length)%a.length;a.forEach(function(x,i){x.classList.toggle('on',i===sel)});a[sel].scrollIntoView({block:'nearest'})}
else if(e.key==='Enter'){if(a[sel<0?0:sel]){e.preventDefault();location.href=a[sel<0?0:sel].href}}else if(e.key==='Escape'){r.hidden=true}});
document.addEventListener('click',function(e){if(!e.target.closest('.sx'))r.hidden=true});
document.addEventListener('keydown',function(e){if(e.key==='/'&&document.activeElement.tagName!=='INPUT'&&document.activeElement.tagName!=='TEXTAREA'){e.preventDefault();q.focus()}});
var p=new URLSearchParams(location.search).get('q');if(p){q.value=p;run()}})();
</script>"""

def head(title, desc, path, og="https://www.npssurveys.com/share.png", ld=None):
    url = "https://www.npssurveys.com" + path
    ldj = f'<script type="application/ld+json">{json.dumps(ld)}</script>' if ld else ""
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#002FA7">
<meta property="og:type" content="website"><meta property="og:site_name" content="NPS Survey CX OS"><meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{og}"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&family=IBM+Plex+Serif:wght@500;600&display=swap">
<style>{CSS}</style><link rel="stylesheet" href="/assets/footer.css?v=1"><link rel="stylesheet" href="/assets/header.css?v=1">
<script src="/assets/track.js"></script>{ldj}</head><body>
{HEADER}'''

def tail():
    return f'''{FOOTER}{SEARCH_JS}<script src="/assets/chat/chat.js" defer></script>
<script src="/assets/header.js?v=1" defer></script></body></html>'''

def contact_and_cta(src):
    return f'''<div class="help">
<a href="mailto:support@saleshub.info"><b>Email support</b><span>support@saleshub.info · answered within one business day</span></a>
<a href="tel:+18337332468"><b>Call us</b><span>1 (833) 733-2468 · US business hours</span></a>
<a href="/#demo"><b>Book a guided setup</b><span>30 minutes, free, in your own org</span></a>
<a href="/help/contact-support/"><b>Before you write</b><span>Six details that get you a one-reply fix</span></a>
</div>
<div class="cta"><div><h2>Not a customer yet?</h2><p>Try NPS Survey CX OS free for 15 days in your own Salesforce org, with every feature switched on. No credit card.</p></div>
<div class="bs"><a class="btn y" href="{appx(src)}" target="_blank" rel="noopener">Start your free 15-day trial</a><a class="btn w" href="/#demo">Book a demo</a></div></div>'''

def card(a, cls=""):
    tag = "Fix" if a["kind"] == "fix" else "How-to"
    return f'<a class="card {cls}" href="/help/{a["slug"]}/"><span class="tag">{tag} · {a["minutes"]} min</span><h3>{esc(a["title"])}</h3><p>{esc(a["summary"])}</p><span class="more">Read it →</span></a>'

def icon(d):
    return f'<span class="ti"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg></span>'

def build_hub():
    pop = "".join(f'<a href="/help/{s}/">{esc(re.sub(r"[“”]","",BY[s]["title"]).split(":")[0])}</a>' for s in POPULAR[:5])
    fixes = [a for a in ARTICLES if a["kind"] == "fix"]
    fixcards = "".join(f'<a class="card fix" href="/help/{a["slug"]}/"><span class="n">{i+1}</span><span><h3 style="font-size:19px">{esc(a["title"])}</h3><p>{esc(a["summary"])}</p></span></a>' for i, a in enumerate(fixes))
    topics = ""
    for tid, name, desc, d in TOPICS:
        items = "".join(f'<li><a href="/help/{a["slug"]}/">{esc(a["title"])}</a></li>' for a in ARTICLES if a["topic"] == tid)
        topics += f'<div class="card" id="t-{tid}">{icon(d)}<h3>{name}</h3><p>{desc}</p><ul class="tl">{items}</ul></div>'
    guides = "".join(f'<a class="card" href="{u}" target="_blank" rel="noopener"><span class="tag">PDF guide</span><h3 style="font-size:20px">{esc(t)}</h3><p>{esc(s)}</p><span class="more">Open or download →</span></a>' for t, s, u, _ in GUIDES)
    vids = "".join(f'<a class="card vid" href="{u}"><span class="play"><img src="{p}" alt="" loading="lazy" width="1280" height="720"></span><div><span class="tag">Video</span><h3 style="font-size:20px">{esc(t)}</h3><p>{esc(s)}</p></div></a>' for t, s, u, p in VIDEOS)
    ld = {"@context": "https://schema.org", "@type": "WebSite", "url": "https://www.npssurveys.com/help/",
          "potentialAction": {"@type": "SearchAction", "target": "https://www.npssurveys.com/help/?q={q}", "query-input": "required name=q"}}
    out = head("Help Center | NPS Survey CX OS for Salesforce",
               "Answers, fixes, guides and videos for NPS Survey CX OS on Salesforce: install, surveys, automation, dashboards, Close the Loop and admin.", "/help/", ld=ld)
    out += f'''<main>
<section class="hh photo"><span class="dots" aria-hidden="true"></span><div class="hw"><p class="kick">Help Center</p><h1>How can we help?</h1>
<p class="lead">Search fixes, step-by-step guides, videos and release notes for NPS Survey CX OS. Most answers take under five minutes.</p>
{searchbox()}<div class="chips"><span style="color:#C9D5F2;font-size:15px;padding:6px 0">Popular:</span>{pop}</div></div></section>

<section class="sec"><div class="hw"><h2>Fix it fast</h2><p class="sub">The problems admins hit most, each with a step-by-step fix and a way to check it worked.</p>
<div class="grid">{fixcards}</div></div></section>

<section class="sec t"><div class="hw"><h2>Browse by topic</h2><p class="sub">Everything for each part of the platform in one place.</p>
<div class="grid">{topics}</div></div></section>

<section class="sec" id="guides"><div class="hw"><h2>Guides and playbooks</h2><p class="sub">Branded PDF guides for admins, CX leaders and your review team. One link each, always the latest version.</p>
<div class="grid">{guides}</div></div></section>

<section class="sec t" id="videos"><div class="hw"><h2>Watch and learn</h2><p class="sub">See it working in the real app, in 4K.</p><div class="grid">{vids}</div>
<p style="margin-top:22px;font-size:16px"><a href="https://www.youtube.com/@saleshubllc" target="_blank" rel="noopener">More videos on YouTube →</a></p></div></section>

<section class="sec" id="learn"><div class="hw"><h2>Learn at your own pace</h2><p class="sub">Role-based learning paths and reference, for admins, CX leads and executives.</p>
<div class="grid">
<a class="card" href="/#learn"><span class="tag">Learning paths</span><h3>Pick the path for your role</h3><p>Admin, CX lead, service manager or executive. Tick off units as you go.</p><span class="more">Start learning →</span></a>
<a class="card" href="/#learn"><span class="tag">Reference</span><h3>Glossary and FAQ</h3><p>NPS, CSAT, CES, closing the loop and every term in the app, in plain English.</p><span class="more">Open the glossary →</span></a>
<a class="card" href="/#learn"><span class="tag">Tool</span><h3>NPS calculator</h3><p>Work out your score from promoters, passives and detractors.</p><span class="more">Calculate →</span></a>
</div></div></section>
<section class="sec t" id="whats-new"><div class="hw"><h2>What’s new</h2><p class="sub">Every release, newest first, kept as a public history.</p>
<div class="rel"><span class="v">Version 2.6</span><span class="pill">Current</span><p>Guided setup, an upgraded Close the Loop, six ready-made roles, brand tone of voice and one package for every plan.</p><a class="btn b" href="/whats-new/">What’s new</a><a class="btn b" href="/release-notes/">All release notes</a></div></div></section>

<section class="sec" id="contact"><div class="hw"><div class="human"><div class="ph" role="img" aria-label="A support specialist with a headset"></div><div class="tx"><p class="kick" style="color:var(--k)">Real people, real answers</p><h2>Still stuck? We’ll fix it with you.</h2><p>Our team answers within one business day, and we’ll get on a call in your own org if that’s faster. Ask Iris in the chat any time, too.</p><a class="btn b" href="mailto:support@saleshub.info">Email support@saleshub.info</a></div></div>{contact_and_cta("hub")}</div></section>
</main>'''
    out += tail()
    return out

def toc(body):
    hs = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
    return "".join(f'<a href="#{i}">{t}</a>' for i, t in hs)

def build_article(a):
    t = TOPIC[a["topic"]]
    shot = f'<figure class="shot"><img src="/assets/product/{a["img"]}.webp" alt="{esc(a["title"])} in NPS Survey CX OS" width="3600" height="2160" loading="lazy"></figure>' if a["img"] else ""
    body = a["body"].strip()
    if shot:  # place the screenshot after the first section
        m = list(re.finditer(r'<h2 id=', body))
        body = body[:m[1].start()] + shot + body[m[1].start():] if len(m) > 1 else body + shot
    related = [x for x in ARTICLES if x["topic"] == a["topic"] and x["slug"] != a["slug"]][:2]
    related += [BY[s] for s in POPULAR if s != a["slug"] and BY[s] not in related][: 3 - len(related)]
    ld = {"@context": "https://schema.org", "@type": "TechArticle" if a["kind"] == "howto" else "Article",
          "headline": re.sub(r"[“”]", '"', a["title"]), "description": a["summary"], "dateModified": "2026-12-02",
          "author": {"@type": "Organization", "name": "SalesHub, LLC"}, "publisher": {"@type": "Organization", "name": "SalesHub, LLC"},
          "about": "NPS Survey CX OS for Salesforce"}
    out = head(f'{re.sub(r"[“”]", "", a["title"])} | NPS Survey CX OS Help', a["summary"], f'/help/{a["slug"]}/', ld=ld)
    tag = "Fix" if a["kind"] == "fix" else "How-to"
    out += f'''<main>
<section class="hh sm"><span class="dots" aria-hidden="true"></span><div class="hw"><p class="crumb"><a href="/help/">Help Center</a> · <a href="/help/#t-{t[0]}">{t[1]}</a></p>
<h1>{esc(a["title"])}</h1><div style="margin:18px 0 0">{searchbox(False)}</div>
<div class="meta"><span>{tag}</span><span>{a["minutes"]} min read</span><span>Applies to version 2.6</span><span>Updated December 2026</span></div></div></section>
<div class="hw"><div class="art"><article class="body">
<p style="font-size:20px;color:var(--ink);margin-top:0">{esc(a["summary"])}</p>
{body}
<div class="fb" id="fb"><b>Did this solve it?</b><button type="button" data-v="yes">Yes</button><button type="button" data-v="no">No</button></div>
</article>
<aside class="toc"><h4>In this article</h4>{toc(body)}
<div class="side"><b>Need a hand?</b>Email <a href="mailto:support@saleshub.info?subject={esc(re.sub(r'[“”]','',a['title']))}">support@saleshub.info</a> or call <a href="tel:+18337332468">1 (833) 733-2468</a>.</div></aside></div></div>
<section class="sec t rl"><div class="hw" style="padding-top:44px"><h2 style="font-size:30px">Related</h2><div class="grid" style="margin-top:20px">{"".join(card(x) for x in related)}</div>
{contact_and_cta("article_" + a["slug"].replace("-", "_"))}</div></section>
</main>
<script>(function(){{var f=document.getElementById('fb');f.addEventListener('click',function(e){{var b=e.target.closest('button');if(!b)return;var v=b.dataset.v;
if(window.gtag)gtag('event','help_feedback',{{article:'{a["slug"]}',helpful:v}});
f.innerHTML=v==='yes'?'<b>Great. Thanks for telling us.</b>':'<b>Sorry it didn’t. Let’s fix it together.</b><p class="msg">Email <a href="mailto:support@saleshub.info?subject=Help%20article:%20{a["slug"]}">support@saleshub.info</a> with a screenshot, or call <a href="tel:+18337332468">1 (833) 733-2468</a>. <a href="/help/contact-support/">What to include</a>.</p>'}})}})();</script>'''
    out += tail()
    return out

def strip(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()

def build_index():
    idx = [dict(t=a["title"], s=a["summary"], k=a["keywords"], b=strip(a["body"])[:900], u=f'/help/{a["slug"]}/', y="Fix" if a["kind"] == "fix" else "How-to") for a in ARTICLES]
    idx += [dict(t=t, s=s, k="guide pdf download documentation " + tp, b="", u=u, y="Guide") for t, s, u, tp in GUIDES]
    idx += [dict(t=t, s=s, k="video watch demo", b="", u=u, y="Video") for t, s, u, _ in VIDEOS]
    idx += [dict(t="Release notes", s="Every release, newest first.", k="release notes version history changelog 2.6 2.5.5 2.4", b="", u="/release-notes/", y="Release"),
            dict(t="What’s new in 2.6", s="Guided setup, Close the Loop, roles and more.", k="new features 2.6 release upgrade", b="", u="/whats-new/", y="Release"),
            dict(t="Full install and setup guide", s="From AppExchange to your first survey.", k="install setup sandbox production trial", b="", u="/install/", y="Guide"),
            dict(t="Product tour", s="Every feature and the problem it solves.", k="features tour capabilities", b="", u="/tour/", y="Guide"),
            dict(t="Pricing and plans", s="CX Lite, CX Pro and CX OS Insights.", k="price pricing cost plans buy", b="", u="/#pricing", y="Plans")]
    for d in sorted(os.listdir(os.path.join(ROOT, "insights"))):
        p = os.path.join(ROOT, "insights", d, "index.html")
        if os.path.isfile(p):
            s = open(p).read()
            tt = re.search(r"<title>(.*?)</title>", s); ds = re.search(r'name="description" content="([^"]*)"', s)
            if tt:
                idx.append(dict(t=html.unescape(tt.group(1).split("|")[0].strip()), s=html.unescape(ds.group(1)) if ds else "", k="insights blog playbook best practice", b="", u=f"/insights/{d}/", y="Playbook"))
    return idx

def main():
    os.makedirs(os.path.join(ROOT, "help"), exist_ok=True)
    open(os.path.join(ROOT, "help/index.html"), "w").write(build_hub())
    for a in ARTICLES:
        d = os.path.join(ROOT, "help", a["slug"]); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(build_article(a))
    json.dump(build_index(), open(os.path.join(ROOT, "help/search-index.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    print(f"Built hub + {len(ARTICLES)} articles")

if __name__ == "__main__":
    main()
    import subprocess, sys as _s  # apply the site look to the pages just built
    subprocess.run([_s.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "new_look.py")], cwd=ROOT, check=True)
