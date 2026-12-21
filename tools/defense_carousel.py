"""Defense LinkedIn carousel: 5 slides 1080x1350 (rendered at 2x), Klein style with depth.
Text sits in its own zone at the top; visuals (real stock photos from brand/photos, product screens) sit below and never under text.
Colors from brand/tokens.css: coral #EB6665 (detractors), grey #98A2B3 (passives), teal #267A72 (promoters), Klein #002FA7."""
import os, sys, io, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, newsletter_covers as nc, qrcode
ROOT = nc.ROOT; OUT = os.path.join(ROOT, "social/2026-12/defense-carousel"); os.makedirs(OUT, exist_ok=True)
URL = "https://npssurveys.com/defense/?utm_source=linkedin&utm_medium=social&utm_campaign=defense_carousel"
q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=20); q.add_data(URL); q.make()
buf = io.BytesIO(); q.make_image(fill_color="#0F1A3D", back_color="white").save(buf, "PNG")
QR = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
PH = lambda f: nc.uri("brand/photos/" + f)
SHOT = nc.uri("social/2026-12/defense-carousel/shot-inbox.jpg")
CORAL, GREY, TEAL, KLEIN, NAVY = "#EB6665", "#98A2B3", "#267A72", "#002FA7", "#0F1A3D"
CSS = plexfont.css() + """*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:"IBM Plex Sans";color:#fff;position:relative;
background:radial-gradient(700px 520px at 92% 8%,rgba(90,140,255,.38),transparent 70%),radial-gradient(800px 600px at 0% 100%,rgba(0,12,60,.55),transparent 70%),linear-gradient(155deg,#0036BF 0%,#002FA7 45%,#001A66 100%)}
.mk{position:absolute;width:760px;height:760px;right:-320px;top:-320px;opacity:.07}
.ring{position:absolute;border:2px solid rgba(157,180,245,.18);border-radius:50%}
.top{position:absolute;left:80px;right:80px;top:72px;display:flex;justify-content:space-between;align-items:center;z-index:5}
.n{font-size:24px;font-weight:600;color:#9DB4F5}
.c{position:absolute;left:80px;right:80px;top:200px;z-index:5}
.k{font-size:26px;font-weight:600;letter-spacing:.1em;text-transform:uppercase;color:#9DB4F5;margin-bottom:20px;display:flex;align-items:center;gap:14px}
.k:before{content:"";width:34px;height:4px;background:#EB6665;border-radius:2px}
h1{font-family:"IBM Plex Serif";font-weight:600;font-size:104px;line-height:1.03}
h2{font-family:"IBM Plex Serif";font-weight:600;font-size:80px;line-height:1.06}
p{font-size:36px;line-height:1.38;color:#D6E2FF;margin-top:22px}
.stage{position:absolute;left:0;right:0;top:700px;height:520px;z-index:3}
.ph{position:absolute;border-radius:28px;overflow:hidden;box-shadow:0 40px 90px rgba(0,8,40,.55),0 0 0 8px rgba(255,255,255,.08)}
.ph img{width:100%;height:100%;object-fit:cover;display:block}
.card{position:absolute;background:#fff;color:#0F1A3D;border-radius:24px;padding:28px 32px;box-shadow:0 34px 80px rgba(0,8,40,.5)}
.card b.l{display:block;font-size:20px;color:#5A6585;font-weight:600;margin-bottom:12px;letter-spacing:.06em;text-transform:uppercase}
.tag{position:absolute;background:#fff;color:#0F1A3D;border-radius:40px;padding:14px 24px;font-size:24px;font-weight:600;box-shadow:0 20px 50px rgba(0,8,40,.45);display:flex;gap:12px;align-items:center;white-space:nowrap}
.dot{width:18px;height:18px;border-radius:50%;flex:none}
.src{position:absolute;left:80px;right:80px;bottom:128px;font-size:20px;color:#9DB4F5;line-height:1.4;z-index:5}
.ft{position:absolute;left:80px;right:80px;bottom:64px;display:flex;justify-content:space-between;font-size:28px;font-weight:600;z-index:5}
.ft span:last-child{color:#9DB4F5}
.big{font-family:"IBM Plex Serif";font-weight:600;font-size:200px;line-height:1;color:#EB6665;white-space:nowrap}
.ppl{display:grid;grid-template-columns:repeat(10,1fr);gap:16px;padding-top:74px}
.pp{height:150px;border-radius:70px 70px 18px 18px;background:rgba(152,162,179,.28);position:relative}
.pp:before{content:"";position:absolute;left:50%;top:-74px;width:62px;height:62px;margin-left:-31px;border-radius:50%;background:inherit}
.pp.on{background:#fff}
.step{position:absolute;width:300px;background:#fff;color:#0F1A3D;border-radius:22px;padding:26px 28px;box-shadow:0 30px 70px rgba(0,8,40,.5)}
.step small{font-size:20px;font-weight:600;color:#5A6585;letter-spacing:.06em;text-transform:uppercase}
.step strong{display:block;font-family:"IBM Plex Serif";font-size:44px;margin:6px 0 8px}
.step span{font-size:24px;line-height:1.3;color:#3A4566}
.bar{height:10px;border-radius:5px;background:#E6EAF4;margin-top:16px;overflow:hidden}.bar i{display:block;height:100%;border-radius:5px}
.qr{position:absolute;right:80px;top:0;width:280px;height:280px;background:#fff;border-radius:24px;padding:24px;box-shadow:0 30px 70px rgba(0,8,40,.5)}
.qr img{width:232px;height:232px;display:block}
.qrl{position:absolute;right:60px;top:300px;width:320px;text-align:center;font-size:22px;font-weight:600;color:#D6E2FF;line-height:1.35}
.cta{position:absolute;display:inline-block;background:#FFD60A;color:#0F1A3D;font-size:30px;font-weight:600;border-radius:48px;padding:22px 38px;white-space:nowrap}"""
def page(n, text, stage="", extra=""):
    return f"""<html><head><style>{CSS}</style></head><body><div class="mk">{nc.MARKW}</div>
<div class="ring" style="width:900px;height:900px;left:-420px;bottom:-520px"></div><div class="ring" style="width:620px;height:620px;left:-280px;bottom:-380px"></div>
<div class="top">{nc.LOCK.replace('height:64px','height:68px')}<span class="n">{n} / 5</span></div>
<div class="c">{text}</div><div class="stage">{stage}</div>{extra}
<div class="ft"><span>npssurveys.com/defense</span><span>{'' if n == 5 else 'Swipe &rarr;'}</span></div></body></html>"""
SCALE = ''.join(f'<span style="flex:1;text-align:center;font-size:30px;font-weight:600;padding:14px 0;border-radius:12px;background:{c};color:{t};{o}">{n}</span>'
                for n, c, t, o in [(1, '#FBE3E3', NAVY, ''), (2, CORAL, '#fff', 'box-shadow:0 0 0 4px ' + NAVY), (3, '#EEF0F4', NAVY, ''), (4, '#E3F1EF', TEAL, ''), (5, TEAL, '#fff', '')])
def tag(color, text, pos):
    return f'<div class="tag" style="{pos}"><span class="dot" style="background:{color}"></span>{text}</div>'
SLIDES = [
 # 1. Hook: an unhappy person, the question nobody asked
 ('<div class="k">Defense feedback</div><h1>Did it work for the Soldier?</h1><p>Most programs can tell you a request was closed. Few can tell you it worked for the person who asked.</p>',
  f'<div class="ph" style="right:80px;top:0;width:420px;height:500px"><img src="{PH("agent-headset.jpg")}" style="object-position:center 25%"></div>'
  f'<div class="card" style="left:80px;top:170px;width:560px"><b class="l">After the request closes</b><div style="font-size:32px;font-weight:600;margin-bottom:18px">Did this solve your problem?</div><div style="display:flex;gap:12px">{SCALE}</div></div>'
  + tag(CORAL, 'Score 2: not solved', 'left:300px;top:60px'), ''),
 # 2. The response gap: 1 in 10 answers
 ('<div class="k">The response gap</div><div class="big">10–12%</div><h2 style="font-size:58px;margin-top:14px">typical response to the Army\'s career and exit surveys</h2>',
  '<div style="position:absolute;left:80px;right:80px;top:20px"><div class="ppl">' + '<div class="pp on"></div>' + '<div class="pp"></div>' * 9 + '</div>'
  '<p style="margin-top:36px">When 9 in 10 people stay silent, leaders steer on a guess.</p></div>',
  '<div class="src">Source: DACES (Army Career and Exit Survey) response rates as reported publicly. No government endorsement implied.</div>'),
 # 3. Too late: cards stepping down in time
 ('<div class="k">Too late to act</div><h2>An annual survey reads like an after action report</h2><p>Feedback has to arrive while someone can still fix it.</p>',
  f'<div class="step" style="left:80px;top:10px"><small>Day 1</small><strong>Service</strong><span>The request is handled</span><div class="bar"><i style="width:8%;background:{KLEIN}"></i></div></div>'
  f'<div class="step" style="left:390px;top:110px"><small>Month 9</small><strong>Survey</strong><span>The annual survey goes out</span><div class="bar"><i style="width:75%;background:{GREY}"></i></div></div>'
  f'<div class="step" style="left:700px;top:210px"><small>Month 12</small><strong>Results</strong><span>The people have moved on</span><div class="bar"><i style="width:100%;background:{CORAL}"></i></div></div>', ''),
 # 4. The fix, in the product: unhappy becomes happy (coral -> grey -> teal, Klein routing)
 ('<div class="k">Already on Salesforce</div><h2>The case system is there. The feedback layer is not.</h2><p>A low score reaches the right person the same day.</p>',
  f'<div class="ph" style="right:80px;top:0;width:380px;height:470px"><img src="{PH("agent-smile.jpg")}" style="object-position:center 20%"></div>'
  f'<div class="ph" style="left:80px;top:0;width:600px;height:300px;border-radius:20px;box-shadow:0 40px 90px rgba(0,8,40,.6),0 0 0 6px #fff"><img src="{SHOT}" style="object-position:left top"></div>'
  + tag(CORAL, 'Low score · not solved', 'left:80px;top:325px')
  + tag(KLEIN, 'Routed to the site lead', 'left:400px;top:325px')
  + tag(GREY, 'Called back · in progress', 'left:80px;top:400px')
  + tag(TEAL, 'Fixed · new score 5', 'left:440px;top:400px'),
  '<div class="src" style="bottom:116px">Product screen with sample data. Army enterprise Salesforce: $5.6B contract vehicle (2026). No government endorsement implied.</div>'),
 # 5. Pilot + CTA + square QR with its label underneath
 ('<div class="k">Start small</div><h2>A 90 day pilot at one site</h2><p>One service line. Short pulse surveys on the records you already keep. Every low score gets an owner and a due date.</p>',
  f'<div class="step" style="left:80px;top:0;width:280px"><small>Day 1</small><strong>Pulse</strong><span>Surveys go live on one service line</span><div class="bar"><i style="width:33%;background:{GREY}"></i></div></div>'
  f'<div class="step" style="left:390px;top:50px;width:280px"><small>Day 30</small><strong>Fix</strong><span>Every low score has an owner</span><div class="bar"><i style="width:66%;background:{KLEIN}"></i></div></div>'
  f'<div class="step" style="left:80px;top:290px;width:590px;padding:22px 28px"><small>Day 90</small><strong style="font-size:38px;margin-bottom:0">Readout to leadership</strong><div class="bar"><i style="width:100%;background:{TEAL}"></i></div></div>'
  f'<div class="qr"><img src="{QR}"></div><div class="qrl">Scan for the defense use cases<br>npssurveys.com/defense</div>',
  '<div class="src">100% native to Salesforce. Use cases for Army, Navy, Air Force and Marine Corps programs. No government endorsement implied.</div>'),
]
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=2)
        for i, (t, s, e) in enumerate(SLIDES, 1):
            pg.set_content(page(i, t, s, e)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
            pg.screenshot(path=os.path.join(OUT, f"slide-{i}.png"))
        b.close()
    ims = [Image.open(os.path.join(OUT, f"slide-{i}.png")).convert("RGB") for i in range(1, 6)]
    ims[0].save(os.path.join(OUT, "SalesHub-Defense-Carousel.pdf"), save_all=True, append_images=ims[1:], resolution=144)
