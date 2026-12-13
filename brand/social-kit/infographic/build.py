"""Infographic ads (Dec 13, 2026). Inspired by a hub-and-spoke 'AI SDR' ad Rashed liked:
one promise, channels in from both sides, one hub, one outcome. Built in our brand:
Klein Blue, one yellow button, IBM Plex, people photo fading into navy, QR on white card.
Run: python3 build.py  -> renders 1080x1350 (4:5) at 2x = 2160x2700 JPGs here."""
import pathlib, asyncio
from playwright.async_api import async_playwright

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
F = (ROOT / "tools/fonts").as_uri()
PHOTOS = (ROOT / "brand/photos/people-ai").as_uri()
LOGO_W = (ROOT / "brand/logo/nps-survey-cx-os-logo-white.svg").as_uri()
QR = (ROOT / "brand/email/footer/qr-appexchange-240.png").as_uri()

I = {  # 24px stroke icons
 "survey": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
 "chat": '<path d="M4 5h16v11H9l-5 4z"/><path d="M8 10h.01M12 10h.01M16 10h.01"/>',
 "case": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5h6v2M3 12h18"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "pulse": '<path d="M3 12h4l3-7 4 14 3-7h4"/>',
 "check": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
 "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/>',
 "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1-4.4-4.3 6.1-.9z"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "money": '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/>',
 "link": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>',
 "bot": '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01"/>',
 "trend": '<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>',
}
def ic(name, color="#002FA7", size=34, sw=2):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{I[name]}</svg>'

def card(icon, title, sub, side):
    col = "#002FA7" if side == "in" else "#267A72"
    bg = "#F4F7FF" if side == "in" else "#EEF7F6"
    return f'''<div class="card {side}"><div class="ib" style="background:{bg}">{ic(icon, col)}</div>
      <div><div class="ct">{title}</div><div class="cs">{sub}</div></div></div>'''

def page(d):
    left = "".join(card(*c, "in") for c in d["left"])
    right = "".join(card(*c, "out") for c in d["right"])
    stats = "".join(f'<div class="st">{ic(s[0], "#002FA7", 30)}<b>{s[1]}</b><span>{s[2]}</span></div>' for s in d["stats"])
    chips = "".join(f'<span>{c}</span>' for c in d["chips"])
    qr = f'<div class="qr"><img src="{QR}"></div><div class="qrl">Scan to try it free</div>' if d.get("qr") else ""
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Plex;src:url({F}/IBMPlexSans-Regular.woff2);font-weight:400}}
@font-face{{font-family:Plex;src:url({F}/IBMPlexSans-Medium.woff2);font-weight:500}}
@font-face{{font-family:Plex;src:url({F}/IBMPlexSans-SemiBold.woff2);font-weight:600}}
@font-face{{font-family:Plex;src:url({F}/IBMPlexSans-Bold.woff2);font-weight:700}}
@font-face{{font-family:PlexSerif;src:url({F}/IBMPlexSerif-SemiBold.woff2);font-weight:600}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1080px;height:1350px;overflow:hidden;font-family:Plex;color:#0F1A3D;background:#fff;position:relative}}
.hero{{position:absolute;inset:0 0 auto 0;height:560px;background:#031659;overflow:hidden}}
.hero img{{position:absolute;left:0;top:0;width:1080px;height:430px;object-fit:cover;object-position:{d["focus"]}}}
.hero:after{{content:"";position:absolute;left:0;right:0;top:170px;height:262px;background:linear-gradient(180deg,rgba(3,22,89,0) 0%,rgba(3,22,89,.55) 55%,#031659 100%)}}
.logo{{position:absolute;left:44px;top:34px;height:64px;z-index:3}}
.logo-bg{{position:absolute;left:0;top:0;width:1080px;height:150px;background:linear-gradient(180deg,rgba(3,22,89,.55),rgba(3,22,89,0));z-index:2}}
.pill{{position:absolute;right:44px;top:44px;z-index:3;background:#fff;color:#002FA7;font-weight:600;font-size:19px;padding:10px 18px;border-radius:999px}}
.hl{{position:absolute;left:0;right:0;top:372px;z-index:3;text-align:center;color:#fff}}
.hl h1{{font-family:PlexSerif;font-weight:600;font-size:{d.get("hsize",58)}px;line-height:1.08;letter-spacing:-.01em}}
.hl h1 em{{font-style:normal;color:#FFD60A}}
.hl p{{margin-top:14px;font-size:24px;color:#C7D5FF}}
.kick{{position:absolute;top:586px;font-size:15px;font-weight:700;letter-spacing:.1em;padding:7px 14px;border-radius:999px}}
.k1{{left:44px;color:#002FA7;background:#DCE6FF}} .k2{{right:44px;color:#267A72;background:#DDEFEC}}
.col{{position:absolute;top:628px;width:342px;display:flex;flex-direction:column;gap:14px}}
.colL{{left:36px}} .colR{{right:36px}}
.card{{height:104px;background:#fff;border:1.5px solid #DCE3F5;border-radius:16px;display:flex;align-items:center;gap:14px;padding:0 16px;box-shadow:0 6px 18px rgba(4,11,38,.07)}}
.ib{{width:58px;height:58px;border-radius:14px;display:flex;align-items:center;justify-content:center;flex:none}}
.ct{{font-weight:600;font-size:21px;line-height:1.15}} .cs{{font-size:17px;color:#5A6787;margin-top:3px;line-height:1.2}}
.hub{{position:absolute;left:390px;top:640px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 50% 40%,#0A2A9A,#002FA7 55%,#00227A);box-shadow:0 0 0 10px #DCE6FF,0 18px 50px rgba(4,11,38,.28);color:#fff;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:2}}
.hub .t{{font-family:PlexSerif;font-size:{d.get("hubsize",34)}px;line-height:1.05;margin-top:8px}}
.hub .s{{font-size:14px;font-weight:600;letter-spacing:.08em;color:#8FB0FF;margin-top:8px}}
.chips{{display:flex;gap:6px;margin-top:14px;flex-wrap:wrap;justify-content:center;width:240px}}
.chips span{{font-size:14px;font-weight:600;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);padding:4px 10px;border-radius:999px}}
svg.wires{{position:absolute;left:0;top:0;z-index:1}}
.res{{position:absolute;left:290px;width:500px;top:996px;height:96px;border-radius:18px;background:#EEF7F6;border:2px solid #267A72;display:flex;align-items:center;gap:18px;padding:0 22px;z-index:2}}
.res .ob{{width:62px;height:62px;border-radius:50%;background:#267A72;display:flex;align-items:center;justify-content:center;flex:none}}
.res b{{font-family:PlexSerif;font-size:27px;font-weight:600;color:#0F1A3D;display:block}}
.res span{{font-size:17px;color:#3F5D5A}}
.stats{{position:absolute;left:36px;right:36px;top:1110px;height:92px;display:grid;grid-template-columns:repeat(4,1fr);border-top:1.5px solid #DCE3F5}}
.st{{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:2px}}
.st+.st{{border-left:1.5px solid #DCE3F5}}
.st b{{font-size:18px;font-weight:700;margin-top:4px}} .st span{{font-size:14px;color:#5A6787}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:138px;background:#031659;display:flex;align-items:center;padding:0 40px;gap:22px;color:#fff}}
.qr{{background:#fff;border-radius:12px;padding:8px;width:104px;height:104px;flex:none}} .qr img{{width:88px;height:88px;display:block}}
.qrl{{font-size:17px;font-weight:600;color:#C7D5FF;width:84px;line-height:1.2}}
.btn{{margin-left:auto;background:#FFD60A;color:#040B26;font-weight:700;font-size:25px;padding:20px 30px;border-radius:999px;white-space:nowrap}}
.url{{font-size:22px;font-weight:600}} .url small{{display:block;font-size:15px;font-weight:400;color:#8FB0FF;margin-top:2px}}
</style></head><body>
<div class="hero"><img src="{PHOTOS}/{d["photo"]}"><div class="logo-bg"></div><img class="logo" src="{LOGO_W}" style="position:absolute;width:auto;height:64px;left:40px;top:30px;object-fit:contain">
<div class="pill">{d["pill"]}</div>
<div class="hl"><h1>{d["h1"]}</h1><p>{d["sub"]}</p></div></div>
<div class="kick k1">{d["kin"]}</div><div class="kick k2">{d["kout"]}</div>
<svg class="wires" width="1080" height="1350" fill="none" stroke-width="3" stroke-linecap="round">
 <g stroke="#3D6BF0" stroke-dasharray="2 9">
  <path d="M378 680 C 410 680, 400 760, 420 770"/><path d="M378 798 L 392 790"/><path d="M378 916 C 410 916, 400 830, 420 820"/></g>
 <g stroke="#267A72" stroke-dasharray="2 9">
  <path d="M660 770 C 680 760, 670 680, 702 680"/><path d="M688 790 L 702 798"/><path d="M660 820 C 680 830, 670 916, 702 916"/></g>
 <path d="M540 950 L540 990" stroke="#267A72" stroke-dasharray="4 8"/>
 <g fill="#3D6BF0" stroke="none"><circle cx="378" cy="680" r="7"/><circle cx="378" cy="798" r="7"/><circle cx="378" cy="916" r="7"/></g>
 <g fill="#267A72" stroke="none"><circle cx="702" cy="680" r="7"/><circle cx="702" cy="798" r="7"/><circle cx="702" cy="916" r="7"/><path d="M532 982 L540 994 L548 982z"/></g>
</svg>
<div class="col colL">{left}</div>
<div class="hub"><svg width="66" height="56" viewBox="12 10 76 82"><path d="M31.07 77.03 A33 33 0 1 1 68.93 77.03" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round"/><circle cx="50" cy="83" r="7" fill="#FFD60A"/></svg>
 <div class="t">{d["hub"]}</div><div class="s">{d["hubsub"]}</div><div class="chips">{chips}</div></div>
<div class="col colR">{right}</div>
<div class="res"><div class="ob">{ic("check","#fff",36,2.4)}</div><div><b>{d["outcome"]}</b><span>{d["outsub"]}</span></div></div>
<div class="stats">{stats}</div>
<div class="foot">{qr}<div class="url">npssurveys.com<small>{d["urlsub"]}</small></div><div class="btn">{d["cta"]}</div></div>
</body></html>'''

ADS = {
 "nps-cx-os-infographic": dict(
  photo="wide-03.jpg", focus="50% 30%", pill="Native on Salesforce AppExchange",
  h1="Every unhappy customer<br>gets a <em>next step.</em>",
  sub="Every survey. Every channel. One loop, closed inside Salesforce.",
  kin="FEEDBACK IN", kout="ACTION OUT",
  left=[("survey","NPS surveys","Email, SMS and web"),("case","CSAT after cases","Sent when a case closes"),("chat","CES and comments","AI reads every reply")],
  right=[("bolt","Detractor alert","Sent to the account owner"),("case","Case or task opened","On the right account"),("pulse","Account health","Updated on the record")],
  hub="NPS Survey<br>CX OS", hubsub="INSIDE SALESFORCE", chips=["NPS","CSAT","CES"],
  outcome="Loop closed", outsub="Customer heard, owner acted, all in Salesforce",
  stats=[("star","Rated 5.0","on AppExchange"),("shield","Data stays","in your Salesforce"),("link","100% native","on the Salesforce Platform"),("clock","15-day trial","free, no card")],
  qr=True, urlsub="SalesHub Support Team", cta="Start your free 15-day trial"),
 "cx360-infographic": dict(
  photo="wide-15.jpg", focus="50% 28%", pill="Any CRM, or none",
  h1="Know which revenue is<br><em>safe, at risk or silent.</em>", hsize=54,
  sub="Surveys, service desk and an AI agent in one place.",
  kin="SIGNALS IN", kout="ACTION OUT",
  left=[("survey","NPS, CSAT, CES","Email, SMS and web"),("case","Service desk","Every ticket, one view"),("bot","Iris, AI agent","Talks with customers 24/7")],
  right=[("pulse","Account NPS","By role, tied to revenue"),("bolt","Save plays","Opened by digital workers"),("trend","Expansion","Surfaced from happy accounts")],
  hub="CX360<br>Standalone", hubsub="ONE CX PLATFORM", hubsize=36, chips=["Surveys","Desk","AI agent"],
  outcome="No silent churn", outsub="Silent accounts surveyed, risk flagged early",
  stats=[("link","Any CRM","or none"),("money","Account health","safe, at risk, silent"),("bot","Iris 24/7","AI agent built in"),("check","Start free","self-serve signup")],
  qr=False, urlsub="CX360 Standalone by SalesHub", cta="Start CX360 Standalone free"),
}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1080,"height":1350}, device_scale_factor=2)
        for name, d in ADS.items():
            html = HERE / f"{name}.html"; html.write_text(page(d))
            await pg.goto(html.as_uri()); await pg.wait_for_timeout(600)
            await pg.screenshot(path=str(HERE / f"{name}-1080x1350.png"))
            html.unlink()
        await b.close()
asyncio.run(main())
from PIL import Image
for name in ADS:
    png = HERE / f"{name}-1080x1350.png"
    Image.open(png).convert("RGB").save(HERE / f"{name}-1080x1350.jpg", quality=92); png.unlink()
print("ok")
