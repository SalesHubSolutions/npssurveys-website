"""Close the Loop issue 05: 6-slide Instagram carousel (1080x1350), Klein style."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, newsletter_covers as nc
ROOT = nc.ROOT; OUT = os.path.join(ROOT, "social/2027-01/ctl-issue-05-carousel")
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
<div class="top">{nc.LOCK.replace('height:64px','height:72px')}<span class="n">{n} / 6</span></div><div class="c">{inner}</div>
<div class="ft"><span>npssurveys.com</span><span>{'' if last else 'Swipe'}</span></div></body></html>"""
def steps(k, t, items):
    return f'<div class="k">{k}</div><h2>{t}</h2>' + "".join(f'<div class="it"><i></i>{x}</div>' for x in items)
SLIDES = [
 '<div class="k">Close the Loop, issue 05</div><h1>Your 2027 CX roadmap on one page</h1><p>Plan the year in the order value arrives: listen, act, measure, expand. One stage per quarter.</p>',
 steps("Q1", "Listen", ["Pick three journey moments that matter most", "One short survey each: the score and why", "Every answer lands on the Contact and Account"]),
 steps("Q2", "Act", ["Every low score gets a named owner", "Alerts go to Slack or Teams", "Tell the customer what you changed"]),
 steps("Q3", "Measure", ["Track closed-loop rate and time to first response", "Compare renewals: followed up vs. not", "Show one chart to leadership"]),
 steps("Q4", "Expand", ["Add one channel: employees, reviews or a new unit", "Invite promoters to refer or review", "Write 2028 from what customers said"]),
 '<div class="k">Free for readers</div><h2>Get the one-page roadmap</h2><p>Fill in your goal, your number and an owner for each quarter. Free in issue 05 of Close the Loop on LinkedIn.</p><p>100% native to Salesforce. Free for 15 days.</p></div><div class="shot"><img src="'+nc.uri('assets/product/act-focus.webp')+'"></div><div>',
]
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
        for i, s in enumerate(SLIDES, 1):
            pg.set_content(page(i, s, i == 6)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.screenshot(path=os.path.join(OUT, f"slide-{i}.png"))
        b.close()

