"""Defense LinkedIn carousel: 5 slides 1080x1350 (rendered at 2x).
Follows the brand social series (brand/social-kit/series-*.jpg) and brand/STYLE-premium-email-ads.md:
logo left + AgentExchange badge right, white pill kicker with coral dot, Plex Serif headline, one support line,
a visual stage (real stock photo from brand/photos + product screen, overlapping, with depth), and a Klein Dark band
with npssurveys.com, AgentExchange and support@ on every slide. One Signal Yellow button, last slide only.
Text never sits on photos. Colors from brand/tokens.css: coral #EB6665, grey #98A2B3, teal #267A72, Klein #002FA7."""
import os, sys, io, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, newsletter_covers as nc, qrcode
from PIL import Image
ROOT = nc.ROOT; OUT = os.path.join(ROOT, "social/2026-12/defense-carousel"); os.makedirs(OUT, exist_ok=True)
URL = "https://npssurveys.com/defense/?utm_source=linkedin&utm_medium=social&utm_campaign=defense_carousel"
q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=0, box_size=20); q.add_data(URL); q.make()
qi = q.make_image(fill_color="#002FA7", back_color="white").convert("RGB")
s = int(qi.width * .22); pad = Image.new("RGB", (s, s), "white")
mk = Image.open(os.path.join(ROOT, "brand/logo-kit/png/nps-survey-mark-klein.png")).convert("RGBA") if os.path.exists(os.path.join(ROOT, "brand/logo-kit/png/nps-survey-mark-klein.png")) else None
if mk:
    mk = mk.resize((int(s * .78),) * 2, Image.LANCZOS); pad.paste(mk, ((s - mk.width) // 2, (s - mk.height) // 2), mk)
    qi.paste(pad, ((qi.width - s) // 2, (qi.height - s) // 2))
buf = io.BytesIO(); qi.save(buf, "PNG"); QR = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
PH = lambda f: nc.uri("brand/photos/" + f)
MIL = lambda f: nc.uri("social/2026-12/defense-carousel/" + f)
SHOT = nc.uri("social/2026-12/defense-carousel/shot-inbox.jpg")
BADGE = nc.uri("brand/partners/badges/agentexchange-h-960.png")
CORAL, GREY, TEAL, KLEIN, NAVY = "#EB6665", "#98A2B3", "#267A72", "#002FA7", "#0F1A3D"
CSS = plexfont.css() + """*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:"IBM Plex Sans";color:#fff;position:relative;
background:radial-gradient(760px 560px at 95% 5%,rgba(61,107,240,.45),transparent 70%),linear-gradient(160deg,#0036BF 0%,#002FA7 50%,#00227A 100%)}
.mk{position:absolute;width:820px;height:820px;right:-330px;top:-260px;opacity:.06}
.top{position:absolute;left:64px;right:64px;top:60px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.badge{background:#fff;border-radius:18px;padding:14px 18px}.badge img{height:58px;display:block}
.c{position:absolute;left:64px;right:64px;top:210px;z-index:5}
.k{display:inline-flex;align-items:center;gap:12px;background:#fff;color:#002FA7;border-radius:999px;padding:10px 22px;font-size:22px;font-weight:600;margin-bottom:30px}
.k:before{content:"";width:14px;height:14px;border-radius:50%;background:#EB6665}
h1{font-family:"IBM Plex Serif";font-weight:600;font-size:92px;line-height:1.05;letter-spacing:-.01em}
h2{font-family:"IBM Plex Serif";font-weight:600;font-size:72px;line-height:1.08;letter-spacing:-.01em}
p{font-size:32px;line-height:1.45;color:#D6E2FF;margin-top:22px;max-width:900px}
.stage{position:absolute;left:0;right:0;top:690px;height:440px;z-index:3}
.ph{position:absolute;border-radius:24px;overflow:hidden;box-shadow:0 18px 50px rgba(4,11,38,.4)}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.card{position:absolute;background:#fff;color:#0F1A3D;border-radius:20px;padding:28px 32px;box-shadow:0 18px 50px rgba(4,11,38,.4)}
.card b.l{display:block;font-size:19px;color:#5A6787;font-weight:600;margin-bottom:12px;letter-spacing:.08em;text-transform:uppercase}
.tag{position:absolute;background:#fff;color:#0F1A3D;border-radius:999px;padding:13px 24px;font-size:23px;font-weight:600;box-shadow:0 14px 40px rgba(4,11,38,.4);display:flex;gap:12px;align-items:center;white-space:nowrap}
.dot{width:16px;height:16px;border-radius:50%;flex:none}
.bg{position:absolute;left:0;right:0;top:520px;bottom:200px;background-size:cover;z-index:1}
.bg:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#002FA7 0%,rgba(0,47,167,.35) 16%,rgba(0,47,167,0) 34%,rgba(0,34,122,0) 80%,#00227A 100%)}
.band{position:absolute;left:0;right:0;bottom:0;height:200px;background:#00227A;z-index:6;padding:34px 64px 0}
.band .u{font-size:30px;font-weight:600}
.band .s{font-size:20px;color:#C7D5FF;margin-top:8px}
.band .note{font-size:17px;color:#8FB0FF;margin-top:14px;line-height:1.4;max-width:820px}
.band .sw{position:absolute;right:64px;top:38px;font-size:26px;font-weight:600;color:#8FB0FF}
.big{font-family:"IBM Plex Serif";font-weight:600;font-size:190px;line-height:1;color:#EB6665;white-space:nowrap;letter-spacing:-.02em}
.ppl{display:grid;grid-template-columns:repeat(10,1fr);gap:18px;padding:70px 64px 0}
.pp{height:140px;border-radius:64px 64px 16px 16px;background:rgba(152,162,179,.32);position:relative}
.pp:before{content:"";position:absolute;left:50%;top:-70px;width:58px;height:58px;margin-left:-29px;border-radius:50%;background:inherit}
.pp.on{background:#fff}
.step{position:absolute;width:290px;background:#fff;color:#0F1A3D;border-radius:20px;padding:34px 32px 32px;box-shadow:0 18px 50px rgba(4,11,38,.4)}
.step small{font-size:19px;font-weight:600;color:#5A6787;letter-spacing:.08em;text-transform:uppercase}
.step strong{display:block;font-family:"IBM Plex Serif";font-weight:600;font-size:42px;margin:12px 0 14px}
.step span{display:block;font-size:23px;line-height:1.45;color:#3A4566;min-height:66px}
.bar{height:10px;border-radius:5px;background:#DCE6FF;margin-top:24px;overflow:hidden}.bar i{display:block;height:100%;border-radius:5px}
.cta{display:inline-block;background:#FFD60A;color:#0F1A3D;font-size:30px;font-weight:600;border-radius:999px;padding:22px 40px;white-space:nowrap}
.qr{position:absolute;right:64px;top:30px;width:220px;height:220px;background:#fff;border-radius:20px;padding:20px}
.qr img{width:180px;height:180px;display:block}
.qrl{position:absolute;right:64px;top:262px;width:220px;text-align:center;font-size:18px;font-weight:600;color:#C7D5FF}"""
def BGDIV(bg, last):
    if not bg: return ""
    f, pos = bg
    return f'<div class="bg" style="background-image:url({MIL(f)});background-position:{pos};{"bottom:330px" if last else ""}"></div>'
def page(n, text, stage="", note="", last=False, bg=""):
    band = (f'<div class="band" style="height:330px;padding-top:44px"><div class="cta">See the defense use cases</div>'
            f'<div class="u" style="margin-top:30px">npssurveys.com/defense</div><div class="s">On Salesforce AgentExchange &middot; support@saleshub.info</div>'
            f'<div class="note" style="max-width:660px">{note}</div>'
            f'<div class="qr"><img src="{QR}"></div><div class="qrl">Scan for the use cases</div></div>') if last else \
           (f'<div class="band"><div class="u">npssurveys.com/defense</div><div class="s">On Salesforce AgentExchange &middot; support@saleshub.info</div>'
            f'<div class="note">{note}</div><div class="sw">{n} / 5 &nbsp;Swipe &rarr;</div></div>')
    return f"""<html><head><style>{CSS}</style></head><body><div class="mk">{nc.MARKW}</div>
<div class="top">{nc.LOCK.replace('height:64px','height:66px')}<div class="badge"><img src="{BADGE}"></div></div>
{BGDIV(bg, last)}<div class="c">{text}</div><div class="stage">{stage}</div>{band}</body></html>"""
SCALE = ''.join(f'<span style="flex:1;text-align:center;font-size:30px;font-weight:600;padding:14px 0;border-radius:12px;background:{c};color:{t};{o}">{n}</span>'
                for n, c, t, o in [(1, '#FBE3E3', NAVY, ''), (2, '#FBE3E3', NAVY, ''), (3, '#EEF0F4', NAVY, ''), (4, '#E3F1EF', TEAL, ''), (5, TEAL, '#fff', '')])
def tag(color, text, pos):
    return f'<div class="tag" style="{pos}"><span class="dot" style="background:{color}"></span>{text}</div>'
ENDORSE = "No government endorsement implied."
SLIDES = [
 # 1. Hook: an unhappy person, the question nobody asked
 dict(text='<div class="k">Defense feedback</div><h1>Did it work for the Soldier?</h1><p>Most programs can tell you a request was closed. Few can tell you it worked for the person who asked.</p>',
      bg=("photo-army.jpg", "60% 18%"), stage=f'<div class="card" style="left:64px;top:190px;width:540px"><b class="l">After the request closes</b><div style="font-size:31px;font-weight:600;margin-bottom:18px">Did this solve your problem?</div><div style="display:flex;gap:12px">{SCALE}</div></div>'
            , note="U.S. Army photo by Sgt. Daphney Black (public domain). " + ENDORSE),
 # 2. The response gap: 1 in 10 answers
 dict(text='<div class="k">The response gap</div><div class="big">10–12%</div><h2 style="font-size:54px;margin-top:16px">typical response to the Army\'s career and exit surveys</h2>',
      stage='<div style="position:absolute;left:0;right:0;top:10px"><div class="ppl">' + '<div class="pp on"></div>' + '<div class="pp"></div>' * 9 + '</div>'
            '<p style="margin:44px 64px 0">When 9 in 10 people stay silent, leaders steer on a guess.</p></div>',
      note="Source: DACES (Army Career and Exit Survey) response rates as reported publicly. " + ENDORSE),
 # 3. Too late: cards stepping down in time, with room to breathe
 dict(text='<div class="k">Too late to act</div><h2>An annual survey reads like an after action report</h2><p style="margin-top:30px">Feedback has to arrive while someone can still fix it.</p>',
      stage=f'<div class="step" style="left:64px;top:0"><small>Day 1</small><strong>Service</strong><span>The request is handled</span><div class="bar"><i style="width:8%;background:{KLEIN}"></i></div></div>'
            f'<div class="step" style="left:395px;top:70px"><small>Month 9</small><strong>Survey</strong><span>The annual survey goes out</span><div class="bar"><i style="width:75%;background:{GREY}"></i></div></div>'
            f'<div class="step" style="left:726px;top:140px"><small>Month 12</small><strong>Results</strong><span>The people have moved on</span><div class="bar"><i style="width:100%;background:{CORAL}"></i></div></div>', note=ENDORSE),
 # 4. The fix, in the product: unhappy becomes happy (coral, Klein, grey, teal)
 dict(text='<div class="k">Already on Salesforce</div><h2>The case system is there. The feedback layer is not.</h2><p>A low score reaches the right person the same day.</p>',
      bg=("photo-af.jpg", "0% 22%"), stage=f'<div class="ph" style="right:64px;top:0;width:620px;height:290px;border-radius:18px;box-shadow:0 18px 50px rgba(4,11,38,.5),0 0 0 6px #fff"><img src="{SHOT}" style="object-position:left top"></div>'
            + '<div style="position:absolute;right:64px;top:318px;width:700px;display:flex;flex-wrap:wrap;justify-content:flex-end;gap:14px">' + ''.join(tag(c, t, 'position:static') for c, t in [(CORAL, 'Low score · not solved'), (KLEIN, 'Routed to the site lead'), (GREY, 'Called back · in progress'), (TEAL, 'Fixed · new score 5')]) + '</div>',
      note="Product screen with sample data. U.S. Air Force photo by SSgt. Daryl Knee (public domain). Army enterprise Salesforce: $5.6B contract vehicle (2026). " + ENDORSE),
 # 5. Pilot + one yellow button + square QR with its label underneath
 dict(text='<div class="k">Start small</div><h2>A 90 day pilot at one site</h2><p>One service line. Short pulse surveys on the records you already keep. Every low score gets an owner and a due date.</p>',
      stage=''.join(f'<div class="card" style="left:64px;top:{t}px;width:952px;padding:22px 32px;display:flex;align-items:center;gap:22px"><span style="font-size:19px;font-weight:600;color:#5A6787;letter-spacing:.08em;width:96px">{d}</span><span style="font-family:IBM Plex Serif;font-weight:600;font-size:30px;flex:1">{w}</span><span class="dot" style="width:20px;height:20px;background:{c}"></span></div>' for t, d, w, c in [(-20, 'DAY 1', 'Surveys go live', GREY), (88, 'DAY 30', 'Every low score owned', KLEIN), (196, 'DAY 90', 'Readout to leadership', TEAL)]),
      note="100% native to Salesforce. Army, Navy, Air Force and Marine Corps use cases. " + ENDORSE, last=True),
]
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
        for i, sl in enumerate(SLIDES, 1):
            pg.set_content(page(i, **sl)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
            pg.screenshot(path=os.path.join(OUT, f"slide-{i}.png"))
        b.close()
    ims = [Image.open(os.path.join(OUT, f"slide-{i}.png")).convert("RGB") for i in range(1, 6)]
    ims[0].save(os.path.join(OUT, "SalesHub-Defense-Carousel.pdf"), save_all=True, append_images=ims[1:], resolution=144)
