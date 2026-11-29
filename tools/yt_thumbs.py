"""Branded YouTube thumbnails (1280x720): bold Plex Sans Condensed headline, real product screen, Klein depth, Loop logo.
Usage: python3 tools/yt_thumbs.py [slug ...]  -> social/youtube/thumbs/<slug>.jpg at 3840x2160 (4K), under YouTube's 2 MB limit"""
import os, sys, base64, json
sys.path.insert(0, os.path.dirname(__file__)); import plexfont
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def b64(p, mime): return f"data:{mime};base64," + base64.b64encode(open(os.path.join(ROOT, p), 'rb').read()).decode()
COND = b64("tools/fonts/IBMPlexSansCondensed-Bold.woff2", "font/woff2")
LOGO = open(os.path.join(ROOT, "brand/logo-kit/svg/nps-survey-logo-white.svg")).read().replace("<svg", "<svg style='height:46px;width:auto;display:block'", 1)
THUMBS = {  # slug: (line1, line2, screen, pill); slugs start with the channel order number
 "01-saved-customer": ("UNHAPPY?", "SAVED.", "act-focus.webp", "100% native to Salesforce"),
 "02-next-step": ("EVERY ANSWER", "NEXT STEP", "inbox-focus.webp", "100% native to Salesforce"),
 "03-every-deal": ("EVERY DEAL", "HEARD", "report-renewal.webp", "100% native to Salesforce"),
 "04-poor-review": ("POOR REVIEW?", "AUTOMATE IT", "case-focus.webp", "100% native to Salesforce"),
 "05-question-types": ("15+ QUESTION", "TYPES", "resp-focus.webp", "100% native to Salesforce"),
 "06-every-account": ("EVERY ACCOUNT", "SEEN", "account-focus.webp", "100% native to Salesforce"),
 "07-your-brand": ("YOUR BRAND", "EVERY SURVEY", "brandkit.webp", "100% native to Salesforce"),
 "08-account-nps": ("ACCOUNT NPS", "FOR MAKERS", "contact-focus.webp", "100% native to Salesforce"),
 "09-build-survey": ("BUILD A SURVEY", "IN MINUTES", "resp.webp", "100% native to Salesforce"),
 "10-win-loss": ("WIN OR LOSE", "KNOW WHY", "opportunity-focus.webp", "100% native to Salesforce"),
 "11-act-themselves": ("SURVEYS", "THAT ACT", "auto-focus.webp", "100% native to Salesforce"),
 "12-churn-champions": ("FROM CHURN", "TO CHAMPIONS", "reviews.webp", "100% native to Salesforce"),
 "14-full-demo": ("FULL DEMO", "START TO END", "dash-focus.webp", "100% native to Salesforce"),
 "15-stop-losing": ("STOP LOSING", "CUSTOMERS", "csat-focus.webp", "100% native to Salesforce"),
 "16-cx-salesforce": ("CX INSIDE", "SALESFORCE", "listen.webp", "100% native to Salesforce"),
 "17-nps-automated": ("NPS FEEDBACK", "AUTOMATED", "desk-focus.webp", "100% native to Salesforce"),
}
def html(l1, l2, screen, pill):
    img = b64("assets/product/" + screen, "image/webp")
    size = 190
    return f"""<div id=t style="width:1280px;height:720px;position:relative;overflow:hidden;color:#fff;font-family:'IBM Plex Sans';
background:radial-gradient(60% 70% at 85% 30%,#3D6BF0 0%,transparent 65%),radial-gradient(70% 70% at 0% 100%,#050C2A 0%,transparent 70%),linear-gradient(135deg,#071338 0%,#002FA7 80%)">
<div style="position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.10) 1px,transparent 1px);background-size:26px 26px;mask-image:linear-gradient(90deg,transparent 30%,#000 90%)"></div>
<div style="position:absolute;right:-120px;top:120px;width:640px;height:500px;border-radius:18px;border:3px solid rgba(255,255,255,.9);overflow:hidden;background:#fff;
transform:perspective(1600px) rotateY(-18deg) rotateX(5deg);image-rendering:high-quality;backface-visibility:hidden;box-shadow:0 40px 90px -20px rgba(0,0,0,.65),0 0 0 10px rgba(143,176,255,.12)"><img src="{img}" style="width:100%;height:100%;object-fit:cover;object-position:left top;display:block"></div>
<div style="position:absolute;left:64px;top:58px;border:2px solid rgba(255,255,255,.6);border-radius:99px;padding:9px 22px;font-size:24px;font-weight:600;background:rgba(7,19,56,.35)">{pill}</div>
<div style="position:absolute;left:60px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center;width:700px;font-family:'Cond';font-weight:700;font-size:{size}px;line-height:.92;letter-spacing:-.01em;text-shadow:0 6px 24px rgba(0,0,0,.45)">
<div class=ln style="white-space:nowrap;width:max-content">{l1}</div><div class=ln style="color:#9DB8FF;white-space:nowrap;width:max-content">{l2}</div></div>
<div style="position:absolute;left:64px;bottom:52px">{LOGO}</div></div>"""
if __name__ == "__main__":
    out = os.path.join(ROOT, "social/youtube/thumbs"); os.makedirs(out, exist_ok=True)
    slugs = sys.argv[1:] or list(THUMBS)
    css = plexfont.css() + f"@font-face{{font-family:'Cond';src:url({COND}) format('woff2');font-weight:700}}*{{margin:0;box-sizing:border-box}}"
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--force-device-scale-factor=3","--enable-prefer-compositing-to-lcd-text"]); pg = b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=3)
        for s in slugs:
            pg.set_content(f"<html><head><style>{css}</style></head><body>{html(*THUMBS[s])}</body></html>"); pg.evaluate("async()=>{await document.fonts.load(\"700 100px Cond\"); await document.fonts.ready}"); pg.evaluate("()=>{const box=document.querySelector('.ln').parentElement;let f=parseFloat(getComputedStyle(box).fontSize);while([...box.querySelectorAll('.ln')].some(l=>l.scrollWidth>690)&&f>60){f-=4;box.style.fontSize=f+'px'}}"); pg.wait_for_timeout(200)
            pg.locator("#t").screenshot(path=f"{out}/{s}.jpg", type="jpeg", quality=90)
            sz = os.path.getsize(f"{out}/{s}.jpg"); q = 86
            while sz > 1_900_000 and q > 70:
                pg.locator("#t").screenshot(path=f"{out}/{s}.jpg", type="jpeg", quality=q); sz = os.path.getsize(f"{out}/{s}.jpg"); q -= 4
            print(s, sz // 1024, "KB")
        b.close()
