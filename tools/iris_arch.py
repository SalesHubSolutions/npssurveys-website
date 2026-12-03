"""Meet Iris: Input -> Iris -> Output brand graphic. 16:9 (3840x2160) and 4:5 (2160x2700)."""
import sys
sys.path.insert(0, '/home/claude/npssurveys-website/tools')
import plexfont, brandprint
from playwright.sync_api import sync_playwright

R = '/home/claude/npssurveys-website'
LOGO_W = open(R + '/brand/logo-kit/svg/nps-survey-logo-white.svg').read()
MARK = open(R + '/brand/logo-kit/svg/nps-survey-mark-klein.svg').read()
LISTING = 'https://appexchange.salesforce.com/appxListingDetail?listingId=fc816a9c-657f-40a0-b361-0f89039a9339&utm_source=iris'
def ico(n): return open(f'/home/claude/reels/logos/{n}-c.svg').read().replace('<svg', '<svg style="width:100%;height:100%;display:block"', 1)
SF = open('/home/claude/reels/logos/salesforce.svg').read().replace('<svg', '<svg fill="#00A1E0" style="width:100%;height:100%;display:block"', 1)

def line(d):  # simple stroke icon in Klein
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="#002FA7" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="width:100%;height:100%">{d}</svg>'
I = {
 'survey': line('<rect x="5" y="3.5" width="14" height="17" rx="2"/><path d="M9 3.5h6v3H9z"/><path d="M8.5 11h7M8.5 14.5h7M8.5 18h4"/>'),
 'chat': line('<path d="M4 5h16v10H9l-5 4z"/><path d="M8 9h8M8 12h5"/>'),
 'book': line('<path d="M4 5.5A2.5 2.5 0 016.5 3H20v15H6.5A2.5 2.5 0 004 20.5z"/><path d="M4 20.5A2.5 2.5 0 016.5 18H20v3H6.5"/>'),
 'case': line('<path d="M5 21V4"/><path d="M5 4h11l-2 4 2 4H5"/>'),
 'shield': line('<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
 'bars': line('<path d="M4 20h16"/><rect x="5" y="11" width="3" height="7"/><rect x="10.5" y="6" width="3" height="12"/><rect x="16" y="9" width="3" height="9"/>'),
 'star': line('<path d="M12 3.5l2.6 5.4 5.9.8-4.3 4.1 1 5.9-5.2-2.8-5.2 2.8 1-5.9-4.3-4.1 5.9-.8z"/>'),
 'lock': line('<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7.5a4 4 0 018 0v3"/>'),
 'check': line('<circle cx="12" cy="12" r="8.5"/><path d="M8 12.2l2.7 2.7L16 9.5"/>'),
}
INPUTS = [('survey', 'Surveys', 'NPS, CSAT and CES answers'),
          ('google', 'Google reviews', 'Your rating and newest reviews'),
          ('sf', 'Salesforce records', 'Accounts, Cases, Contacts'),
          ('chat', 'Customer chats', 'Questions on your website'),
          ('book', 'Help articles', 'Your answers, kept current')]
OUTPUTS = [('case', 'Follow-ups', 'Routed to the right owner'),
           ('shield', 'Accounts at risk', 'Caught before renewal'),
           ('bars', 'Feedback themes', 'What customers keep saying'),
           ('digest', 'Weekly CX digest', 'In email, Slack and Teams'),
           ('star', 'Promoter referrals', 'Happy customers, new pipeline')]

def icon_html(k):
    if k == 'google': return ico('google')
    if k == 'sf': return SF
    if k == 'digest': return f'<span style="position:relative;display:block;width:100%;height:100%"><span style="position:absolute;left:-6px;top:-6px;width:62%;height:62%">{ico("slack")}</span><span style="position:absolute;right:-6px;bottom:-6px;width:62%;height:62%">{ico("microsoftteams")}</span></span>'
    return I[k]

def boxes(items, side):
    return ''.join(f'<div class="bx {side}"><div class="ic">{icon_html(k)}</div><div><b>{t}</b><span>{s}</span></div></div>' for k, t, s in items)

CSS = plexfont.css() + """
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:"IBM Plex Sans";color:#0F1A3D;background:#002FA7;overflow:hidden}
.frame{position:absolute;inset:0;background:#002FA7}
.frame:before{content:"";position:absolute;width:1400px;height:1400px;border-radius:50%;border:140px solid rgba(255,255,255,.05);right:-420px;top:-520px}
.card{position:absolute;background:#F5F8FF;border-radius:36px;overflow:hidden;box-shadow:0 40px 90px -30px rgba(0,10,60,.55)}
.k{font-weight:600;font-size:17px;letter-spacing:.08em;text-transform:uppercase;color:#002FA7}
h1{font-family:"IBM Plex Serif";font-weight:600;letter-spacing:-.01em;line-height:1.06;color:#0F1A3D}
.col h2{font-family:"IBM Plex Serif";font-weight:600;font-size:40px;color:#0F1A3D;letter-spacing:-.01em;margin-bottom:22px}
.bx{display:flex;align-items:center;gap:18px;border-radius:20px;padding:16px 22px;height:92px;position:relative}
.bx.in{border:2.5px dashed #9AAAD0;background:rgba(255,255,255,.55)}
.bx.out{border:2px solid #C9D6F5;background:#fff;box-shadow:0 14px 30px -18px rgba(0,47,167,.35)}
.bx .ic{width:54px;height:54px;flex:none;border-radius:14px;background:#E8EEFC;padding:11px;display:flex;align-items:center;justify-content:center}
.bx b{display:block;font-size:24px;font-weight:600;color:#0F1A3D;line-height:1.2}
.bx span{display:block;font-size:17px;color:#5A6787;margin-top:3px}
.core{position:relative;border:4px solid #002FA7;border-radius:30px;background:#fff;box-shadow:0 30px 70px -30px rgba(0,47,167,.5)}
.tab{position:absolute;left:50%;top:-24px;transform:translateX(-50%);background:#E8EEFC;border:2px solid #C9D6F5;color:#002FA7;font-weight:600;font-size:20px;padding:8px 24px;border-radius:14px;white-space:nowrap}
.pillars{display:flex}
.pl{flex:1;text-align:center;padding:0 14px}
.pl+.pl{border-left:2px solid #E3E9F7}
.pl .pi{width:72px;height:72px;margin:0 auto 16px}
.pl b{display:block;font-size:22px;font-weight:600;line-height:1.25}
.pl span{display:block;font-size:16px;color:#5A6787;margin-top:6px;line-height:1.35}
.team{border-top:2px solid #E3E9F7;text-align:center;color:#5A6787;font-size:17px}
.team b{color:#002FA7;font-weight:600}
.orb{position:absolute;border-radius:50%;background:#fff;border:6px solid #002FA7;box-shadow:0 0 0 18px rgba(0,47,167,.08),0 30px 60px -20px rgba(0,47,167,.5);display:flex;align-items:center;justify-content:center}
.orb .m{width:58%;height:58%}.orb .m svg{width:100%;height:100%;display:block}
.orbl{position:absolute;text-align:center;font-family:"IBM Plex Serif";font-weight:600;color:#0F1A3D}
.orbl small{display:block;font-family:"IBM Plex Sans";font-weight:600;font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#002FA7;margin-top:2px}
svg.wires{position:absolute;inset:0;pointer-events:none}
.foot{position:absolute;display:flex;align-items:center;color:#fff}
.foot .lg svg{height:78px!important;width:auto!important;display:block}
.foot .site{font-family:"IBM Plex Serif";font-weight:600;font-size:34px}
.foot .tr{font-size:18px;color:#D6E2FF}
.btn{background:#FFD60A;color:#0F1A3D;font-weight:700;font-size:22px;border-radius:99px;padding:18px 32px;white-space:nowrap}
.qrc{background:#fff;border-radius:18px;padding:12px 12px 8px;text-align:center}
.qrc div.l{font-size:13px;font-weight:600;color:#0F1A3D;margin-top:6px}
"""

TAB = '<div class="tab">Iris · AI CX agent</div>'
PILLARS = f"""<div class="pillars">
 <div class="pl"><div class="pi">{SF}</div><b>Native to Salesforce</b><span>Lives in your org,<br>on your records</span></div>
 <div class="pl"><div class="pi">{I['lock']}</div><b>Sees what you see</b><span>Follows each user's<br>sharing and access</span></div>
 <div class="pl"><div class="pi">{I['check']}</div><b>You confirm</b><span>Every change waits<br>for your OK</span></div>
</div>"""
TEAM = 'Leads 8 digital workers: <b>Aria · Nova · Echo · Scout · Sage · Atlas · Lumen · Vega</b>'

def foot(qr_px):
    return (f'<div class="lg">{LOGO_W}</div>'
            f'<div style="flex:1"></div>'
            f'<div style="text-align:right;margin-right:28px"><div class="site">npssurveys.com</div><div class="tr">5-star customer reviews on AgentExchange</div></div>'
            f'<div class="btn" style="margin-right:28px">Start your free 15-day trial</div>'
            f'<div class="qrc">{brandprint.qr(LISTING, qr_px)}<div class="l">Scan for AppExchange</div></div>')

def wide():
    # 1920x1080 CSS -> 3840x2160 at DPR 2
    return f"""<div class="frame"></div>
<div class="card" style="left:48px;top:44px;width:1824px;height:842px">
 <div style="position:absolute;left:64px;top:46px"><div class="k">Meet Iris</div>
  <h1 style="font-size:56px;margin-top:12px">One AI agent for your whole <span style="color:#002FA7">customer experience.</span></h1></div>
 <svg class="wires" id="w"></svg>
 <div class="col" style="position:absolute;left:64px;top:206px;width:410px"><h2>Input</h2><div class="gap">{boxes(INPUTS,'in')}</div></div>
 <div class="col" style="position:absolute;right:64px;top:206px;width:410px"><h2 style="text-align:right">Output</h2><div class="gap">{boxes(OUTPUTS,'out')}</div></div>
 <div class="orb" id="orb" style="left:842px;top:150px;width:140px;height:140px"><div class="m">{MARK}</div></div>
 <div class="core" id="core" style="position:absolute;left:556px;top:380px;width:712px;height:400px">
  {TAB}<div style="padding:64px 30px 0">{PILLARS}</div>
  <div class="team" style="position:absolute;left:30px;right:30px;bottom:0;padding:22px 0 26px">{TEAM}</div>
 </div>
</div>
<div class="foot" style="left:72px;right:72px;bottom:22px;height:170px">{foot(112)}</div>
<style>.gap{{display:flex;flex-direction:column;gap:14px}}</style>"""

def tall():
    # 1080x1350 CSS -> 2160x2700 at DPR 2
    def grid(items, side): return ''.join(f'<div class="bx {side}" style="height:84px;padding:12px 16px"><div class="ic" style="width:48px;height:48px;padding:10px">{icon_html(k)}</div><div><b style="font-size:21px">{t}</b><span style="font-size:15px">{s}</span></div></div>' for k, t, s in items)
    return f"""<div class="frame"></div>
<div class="card" style="left:36px;top:36px;width:1008px;height:1080px">
 <div style="position:absolute;left:44px;top:38px;right:44px"><div class="k">Meet Iris</div>
  <h1 style="font-size:50px;margin-top:10px">One AI agent for your whole <span style="color:#002FA7">customer experience.</span></h1></div>
 <svg class="wires" id="w"></svg>
 <div class="col" style="position:absolute;left:44px;top:212px;width:410px"><h2 style="font-size:32px;margin-bottom:14px">Input</h2><div class="gap">{grid(INPUTS,'in')}</div></div>
 <div class="col" style="position:absolute;right:44px;top:212px;width:410px"><h2 style="font-size:32px;margin-bottom:14px;text-align:right">Output</h2><div class="gap">{grid(OUTPUTS,'out')}</div></div>
 <div class="core" id="core" style="position:absolute;left:44px;right:44px;top:780px;height:262px">
  {TAB}<div style="padding:40px 20px 0;transform:scale(.9);transform-origin:top center">{PILLARS}</div>
  <div class="team" style="position:absolute;left:24px;right:24px;bottom:0;padding:12px 0 14px;font-size:15px">{TEAM}</div>
 </div>
</div>
<div class="foot" style="left:44px;right:44px;bottom:28px;height:180px;flex-wrap:wrap">
 <div style="display:flex;flex-direction:column;gap:14px"><div class="lg">{LOGO_W}</div><div><div class="site" style="font-size:30px">npssurveys.com</div><div class="tr" style="font-size:16px">5-star customer reviews on AgentExchange</div></div></div>
 <div style="flex:1"></div><div class="btn" style="margin-right:22px;font-size:20px;padding:16px 26px">Start your free 15-day trial</div>
 <div class="qrc">{brandprint.qr(LISTING, 124)}<div class="l">Scan for AppExchange</div></div></div>
<style>.gap{{display:flex;flex-direction:column;gap:12px}}</style>"""

WIRES = """(mode) => {
 const svg=document.getElementById('w'), card=svg.parentElement.getBoundingClientRect(), core=document.getElementById('core').getBoundingClientRect(), oe=document.getElementById('orb'), orb=oe?oe.getBoundingClientRect():null;
 const P=(x,y)=>[x-card.left,y-card.top]; let d='';
 const ins=[...document.querySelectorAll('.bx.in')], outs=[...document.querySelectorAll('.bx.out')];
 const add=(a,b,c)=>{d+=`<path d="M${a[0]},${a[1]} C${(a[0]+b[0])/2},${a[1]} ${(a[0]+b[0])/2},${b[1]} ${b[0]},${b[1]}" stroke="${c}" stroke-width="2.6" stroke-dasharray="6 7" fill="none"/>`;};
 if(mode==='wide'){
  ins.forEach((e,i)=>{const r=e.getBoundingClientRect(); add(P(r.right,r.top+r.height/2),P(core.left,core.top+60+i*(core.height-120)/4),'#9AAAD0');});
  outs.forEach((e,i)=>{const r=e.getBoundingClientRect(); add(P(core.right,core.top+60+i*(core.height-120)/4),P(r.left,r.top+r.height/2),'#5C7FD6');});
 } else {
  const cx=card.width/2, ty=core.top-card.top-24;
  const v=(a,b,c)=>{d+=`<path d="M${a[0]},${a[1]} C${b[0]},${a[1]} ${b[0]},${a[1]} ${b[0]},${b[1]}" stroke="${c}" stroke-width="2.6" stroke-dasharray="6 7" fill="none"/>`;};
  const top=ins[0].getBoundingClientRect().top-card.top+40;
  d+=`<path d="M${cx},${top} V${ty}" stroke="#002FA7" stroke-width="3" stroke-dasharray="4 8" fill="none"/>`;
  [...ins,...outs].forEach((e,i)=>{const r=e.getBoundingClientRect(), y=r.top+r.height/2-card.top, isIn=i<ins.length;
    const x0=isIn?r.right-card.left:cx+14, x1=isIn?cx-14:r.left-card.left;
    d+=`<path d="M${x0},${y} H${x1}" stroke="${isIn?'#9AAAD0':'#5C7FD6'}" stroke-width="2.6" stroke-dasharray="6 7" fill="none"/>`;
    d+=`<circle cx="${isIn?x1+14:x0-14}" cy="${y}" r="6" fill="#002FA7"/>`;});
 }
 if(mode==='wide'){const c=P(orb.left+orb.width/2,orb.bottom); d+=`<path d="M${c[0]},${c[1]+10} V${core.top-card.top-26}" stroke="#002FA7" stroke-width="3" stroke-dasharray="4 7" fill="none"/>`;
  d+=`<path d="M${P(0,0)[0]+480},${c[1]-orb.height/2} H${c[0]-orb.width/2-30} M${c[0]+orb.width/2+30},${c[1]-orb.height/2} H${card.width-480}" stroke="#C9D6F5" stroke-width="3" fill="none"/>`;}
 svg.setAttribute('viewBox',`0 0 ${card.width} ${card.height}`); svg.setAttribute('width',card.width); svg.setAttribute('height',card.height); svg.innerHTML=d;
}"""

out = '/home/claude/npssurveys-website/assets/social/'
with sync_playwright() as p:
    b = p.chromium.launch()
    for mode, (w, h), body, name in [('wide', (1920, 1080), wide(), 'meet-iris-16x9-4k.png'), ('tall', (1080, 1350), tall(), 'meet-iris-4x5-linkedin.png')]:
        pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2)
        pg.set_content(f'<html><head><style>{CSS}</style></head><body style="width:{w}px;height:{h}px">{body}</body></html>')
        pg.evaluate('async()=>{await document.fonts.ready}')
        pg.evaluate(WIRES, mode)
        pg.screenshot(path=out + name)
        print(name)
    b.close()
