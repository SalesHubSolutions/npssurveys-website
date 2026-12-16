"""Close the Loop issue 03: 5-slide Instagram carousel (1080x1350), Klein style."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, newsletter_covers as nc
ROOT = nc.ROOT; OUT = os.path.join(ROOT, "social/2026-12/ctl-issue-03-carousel")
CSS = plexfont.css() + """*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;overflow:hidden;font-family:"IBM Plex Sans";color:#fff;
background:linear-gradient(150deg,#002FA7 0%,#001A66 100%);position:relative}
.mk{position:absolute;width:760px;height:760px;right:-300px;top:-300px;opacity:.08}
.top{position:absolute;left:80px;right:80px;top:72px;display:flex;justify-content:space-between;align-items:center}
.n{font-size:24px;font-weight:600;color:#9DB4F5}
.c{position:absolute;left:80px;right:80px;top:230px}
.k{font-size:30px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5;margin-bottom:22px}
h1{font-family:"IBM Plex Serif";font-weight:600;font-size:112px;line-height:1.04}
h2{font-family:"IBM Plex Serif";font-weight:600;font-size:104px;line-height:1.04;margin-bottom:56px}
p{font-size:44px;line-height:1.36;color:#D6E2FF;margin-top:28px}
.it{display:flex;gap:26px;font-size:48px;line-height:1.3;color:#D6E2FF;margin-bottom:48px}.it i{flex:none;width:38px;height:38px;border:4px solid #9DB4F5;border-radius:8px;margin-top:10px}
.ft{position:absolute;left:80px;right:80px;bottom:72px;display:flex;justify-content:space-between;font-size:32px;font-weight:600}
.ft span:last-child{color:#9DB4F5}.shot{position:absolute;left:80px;right:-40px;bottom:140px;height:330px;border-radius:18px 0 0 18px;overflow:hidden;box-shadow:0 20px 60px rgba(0,0,0,.35)}.shot img{width:100%;height:100%;object-fit:cover;object-position:left top}"""
def page(n, inner, last=False):
    return f"""<html><head><style>{CSS}</style></head><body><div class="mk">{nc.MARKW}</div>
<div class="top">{nc.LOCK.replace('height:64px','height:72px')}<span class="n">{n} / 5</span></div><div class="c">{inner}</div>
<div class="ft"><span>npssurveys.com</span><span>{'' if last else 'Swipe'}</span></div></body></html>"""
def steps(k, t, items):
    return f'<div class="k">{k}</div><h2>{t}</h2>' + "".join(f'<div class="it"><i></i>{x}</div>' for x in items)
SLIDES = [
 '<div class="k">Close the Loop, issue 03</div><h1>GetFeedback Direct retires <span style="white-space:nowrap">December 31</span></h1><p>Surveys stop collecting answers and Salesforce mappings stop working. Here is a nine-day plan to keep your feedback in Salesforce.</p>',
 steps("Days 1 to 3", "Take stock", ["List every survey and what sends it", "Note each Salesforce mapping", "Export your response history to CSV", "Name an owner for the switch and for low scores"]),
 steps("Days 4 to 6", "Rebuild and test", ["Rebuild each survey, same wording and scales", "Re-create each trigger: Case, Opportunity, renewal", "Map answers to the same fields", "Test in a sandbox"]),
 steps("Days 7 to 9", "Go live", ["Switch surveys on one at a time", "Every low score gets an owner and a due date", "Check answers land on the right records", "Turn off the old surveys once your export is safe"]),
 '<div class="k">Free for readers</div><h2>Get the switch checklist</h2><p>Twelve checks on one page, free in issue 03 of Close the Loop on LinkedIn.</p><p>100% native to Salesforce. Free for 15 days.</p></div><div class="shot"><img src="'+nc.uri('assets/product/auto-focus.webp')+'"></div><div>',
]
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
        for i, s in enumerate(SLIDES, 1):
            pg.set_content(page(i, s, i == 5)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(OUT, f"slide-{i}.png"))
        b.close()
