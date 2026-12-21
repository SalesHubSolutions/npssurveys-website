"""Defense LinkedIn carousel: 5 slides 1080x1350, Klein style, PDF + PNGs."""
import os, sys, io, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, newsletter_covers as nc, qrcode
ROOT = nc.ROOT; OUT = os.path.join(ROOT, "social/2026-12/defense-carousel"); os.makedirs(OUT, exist_ok=True)
URL = "https://npssurveys.com/defense/?utm_source=linkedin&utm_medium=social&utm_campaign=defense_carousel"
q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=20); q.add_data(URL); q.make()
buf = io.BytesIO(); q.make_image(fill_color="#002FA7", back_color="white").save(buf, "PNG")
QR = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()
CSS = plexfont.css() + """*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:"IBM Plex Sans";color:#fff;
background:linear-gradient(150deg,#002FA7 0%,#001A66 100%);position:relative}
.mk{position:absolute;width:760px;height:760px;right:-300px;top:-300px;opacity:.08}
.top{position:absolute;left:80px;right:80px;top:72px;display:flex;justify-content:space-between;align-items:center}
.n{font-size:24px;font-weight:600;color:#9DB4F5}
.c{position:absolute;left:80px;right:80px;top:230px}
.k{font-size:28px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5;margin-bottom:22px}
h1{font-family:"IBM Plex Serif";font-weight:600;font-size:108px;line-height:1.04}
h2{font-family:"IBM Plex Serif";font-weight:600;font-size:88px;line-height:1.06;margin-bottom:40px}
p{font-size:40px;line-height:1.38;color:#D6E2FF;margin-top:26px}
.big{font-family:"IBM Plex Serif";font-weight:600;font-size:230px;line-height:1;color:#F46767;margin:10px 0 18px;white-space:nowrap}
.src{position:absolute;left:80px;right:80px;bottom:150px;font-size:22px;color:#9DB4F5;line-height:1.4}
.ft{position:absolute;left:80px;right:80px;bottom:72px;display:flex;justify-content:space-between;font-size:30px;font-weight:600}
.ft span:last-child{color:#9DB4F5}
.card{background:#fff;color:#0F1A3D;border-radius:26px;padding:34px 38px;box-shadow:0 24px 60px rgba(0,0,0,.35);margin-top:40px}
.card b{display:block;font-size:24px;color:#5A6585;font-weight:600;margin-bottom:14px;letter-spacing:.04em;text-transform:uppercase}
.row{display:flex;align-items:center;gap:20px;font-size:34px;font-weight:600;padding:14px 0;border-top:1px solid #E6EAF4}
.row:first-of-type{border-top:0}.dot{width:22px;height:22px;border-radius:50%;flex:none}
.tl{display:flex;gap:18px;margin-top:44px}.tl div{flex:1;border-top:6px solid #9DB4F5;padding-top:20px;font-size:30px;line-height:1.3;color:#D6E2FF}
.tl div strong{display:block;font-size:40px;color:#fff;margin-bottom:8px}
.qrc{position:absolute;right:80px;bottom:150px;background:#fff;border-radius:22px;padding:22px 22px 14px;text-align:center}
.qrc img{width:230px;height:230px;display:block}.qrc span{display:block;color:#0F1A3D;font-size:20px;font-weight:600;margin-top:10px}
.cta{display:inline-block;background:#FFD60A;color:#0F1A3D;font-size:36px;font-weight:600;border-radius:48px;padding:24px 44px;margin-top:44px}
.ne{position:absolute;left:80px;bottom:150px;font-size:22px;color:#9DB4F5;width:520px;line-height:1.4}"""
def page(n, inner, foot=""):
    return f"""<html><head><style>{CSS}</style></head><body><div class="mk">{nc.MARKW}</div>
<div class="top">{nc.LOCK.replace('height:64px','height:72px')}<span class="n">{n} / 5</span></div><div class="c">{inner}</div>{foot}
<div class="ft"><span>npssurveys.com/defense</span><span>{'' if n == 5 else 'Swipe'}</span></div></body></html>"""
SLIDES = [
 ('<div class="k">Defense feedback</div><h1>Did it work for the Soldier?</h1><p>Most programs can tell you a request was closed. Few can tell you it worked for the person who asked.</p><div class="card"><b>One question, after the request closes</b><div style="font-size:36px;font-weight:600;margin-bottom:22px">Did this solve your problem?</div><div style="display:flex;gap:14px">'+''.join(f'<span style="flex:1;text-align:center;font-size:34px;font-weight:600;padding:18px 0;border-radius:14px;background:{c};color:{t}">{n}</span>' for n,c,t in [(1,'#FDE3E3','#0F1A3D'),(2,'#FDE3E3','#0F1A3D'),(3,'#EEF1F8','#0F1A3D'),(4,'#E3EAFB','#002FA7'),(5,'#002FA7','#fff')])+'</div></div>', ''),
 ('<div class="k">The response gap</div><div class="big">10–12%</div><h2 style="font-size:64px">typical response to the Army\'s career and exit surveys</h2><p>When 9 in 10 people stay silent, leaders steer on a guess.</p>',
  '<div class="src">Source: DACES (Army Career and Exit Survey) response rates as reported publicly. No government endorsement implied.</div>'),
 ('<div class="k">Too late to act</div><h2>An annual survey reads like an after action report</h2><div class="tl"><div><strong>Day 1</strong>The service is delivered</div><div><strong>Month 9</strong>The survey goes out</div><div><strong>Month 12</strong>Results arrive, the people have moved</div></div><p>Feedback has to arrive while someone can still fix it.</p>', ''),
 ('<div class="k">Already on Salesforce</div><h2>The case system is already there. The feedback layer is missing.</h2><div class="card"><b>A low score, the same day</b><div class="row"><span class="dot" style="background:#F46767"></span>Score 2 of 5 on a closed request</div><div class="row"><span class="dot" style="background:#002FA7"></span>Routed to the site lead</div><div class="row"><span class="dot" style="background:#267A72"></span>Due in 2 days, tracked to closed</div></div>',
  '<div class="src">The Army runs enterprise Salesforce through a $5.6B contract vehicle (2026). No government endorsement implied.</div>'),
 ('<div class="k">Start small</div><h2>A 90 day pilot at one site</h2><p>One service line. Short pulse surveys on the records you already keep. Every low score gets an owner and a due date. A readout at day 90.</p><div class="cta">See the defense use cases</div>',
  f'<div class="ne">100% native to Salesforce. Use cases for Army, Navy, Air Force and Marine Corps programs. No government endorsement implied.</div><div class="qrc"><img src="{QR}"><span>Scan for npssurveys.com/defense</span></div>'),
]
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
        for i, (s, f) in enumerate(SLIDES, 1):
            pg.set_content(page(i, s, f)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(OUT, f"slide-{i}.png"))
        b.close()
    ims = [Image.open(os.path.join(OUT, f"slide-{i}.png")).convert("RGB") for i in range(1, 6)]
    ims[0].save(os.path.join(OUT, "SalesHub-Defense-Carousel.pdf"), save_all=True, append_images=ims[1:], resolution=72)
