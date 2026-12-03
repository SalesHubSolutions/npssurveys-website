"""Close the Loop issue 02 (Dec 8, 2026): cover + gift (journey question bank, one Letter page)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, brandprint, newsletter_covers as nc
ROOT = nc.ROOT
LIST = "https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue02"
SITE = "https://npssurveys.com/?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue02"
cover = nc.cover("Close the Loop, issue 02", "Where the customer journey breaks", "Six stages, one question at each, and an owner for every answer.", shot="assets/product/case-focus.webp")
ROWS = [
 ("01","Awareness","Campaign member added","How did you first hear about us?","What made you want to learn more?","Marketing"),
 ("02","Consideration","Lead or early Opportunity stage","What is the one thing you still need to know before you decide?","What else are you comparing us with?","Sales rep"),
 ("03","Decision","Opportunity closed won or lost","How easy was it to buy from us?","Lost: what was the main reason for your choice?","Sales leader"),
 ("04","Service","Case closed","How satisfied are you with how we handled your request?","What one thing could we have done better?","Service team lead"),
 ("05","Adoption","Onboarding complete, then day 30","How well is this helping you do what you set out to do?","Where did you get stuck?","Customer success"),
 ("06","Loyalty","60 days before renewal","How likely are you to recommend us to a friend or colleague?","What is the main reason for your score?","Account owner"),
]
rows = "".join(f'<tr><td class="n">{n}</td><td><b>{s}</b><span>{t}</span></td><td class="q">{q}</td><td>{f}</td><td>{o}</td></tr>' for n,s,t,q,f,o in ROWS)
gift = f"""<html><head><style>{plexfont.css()}
@page{{size:Letter;margin:0}}*{{margin:0;box-sizing:border-box}}body{{font-family:"IBM Plex Sans";color:#fff}}
.pg{{width:8.5in;height:11in;padding:.55in .55in .45in;background:linear-gradient(135deg,#002FA7 0%,#001A66 100%);position:relative;overflow:hidden;display:flex;flex-direction:column}}
.mk{{position:absolute;width:5.2in;height:5.2in;right:-2in;top:-2in;opacity:.08}}
.k{{font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5}}
h1{{font-family:"IBM Plex Serif";font-weight:600;font-size:30pt;line-height:1.08;margin:8px 0 8px}}
.lead{{font-size:12pt;line-height:1.4;color:#D6E2FF;max-width:6in}}
table{{width:100%;border-collapse:separate;border-spacing:0 6px;margin-top:16px;font-size:9.5pt;line-height:1.35}}
th{{text-align:left;font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5;padding:0 8px 2px}}
td{{background:rgba(255,255,255,.07);padding:9px 8px;vertical-align:top;color:#D6E2FF}}
td:first-child{{border-radius:10px 0 0 10px}}td:last-child{{border-radius:0 10px 10px 0}}
td b{{display:block;font-family:"IBM Plex Serif";font-size:11pt;color:#fff}}td span{{display:block;font-size:8pt;color:#9DB4F5;margin-top:2px}}
td.n{{font-family:"IBM Plex Serif";font-weight:600;font-size:18pt;color:#9DB4F5;width:.45in}}td.q{{color:#fff;font-weight:500;width:2.15in}}
.rules{{display:flex;gap:8px;margin-top:10px}}.r{{flex:1;background:rgba(255,255,255,.1);border-radius:10px;padding:10px 11px;font-size:9.5pt;line-height:1.35;color:#D6E2FF}}.r b{{display:block;font-family:"IBM Plex Serif";font-size:11pt;color:#fff;margin-bottom:3px}}
.cta{{margin-top:auto;display:flex;align-items:center;gap:14px;background:rgba(255,255,255,.08);border-radius:14px;padding:12px 14px}}
.cta p{{flex:1;font-size:9.5pt;line-height:1.4;color:#D6E2FF}}.cta p b{{font-family:"IBM Plex Serif";font-size:11pt;color:#fff;display:block}}
.btn{{display:inline-block;margin-top:7px;background:#FFD60A;color:#0F1A3D;border-radius:99px;padding:6px 14px;font-size:10.5pt;font-weight:600;text-decoration:none}}
.ft{{margin-top:8px}}</style></head><body><div class="pg"><div class="mk">{nc.MARKW}</div>
<div class="k">Close the Loop, issue 02 · Free for readers</div>
<h1>The journey question bank</h1>
<p class="lead">One short question at each of the six stages, the Salesforce moment that sends it, and the person who acts on a low answer.</p>
<table><tr><th></th><th>Stage and trigger</th><th>The one question</th><th>Follow-up (open text)</th><th>Owner of a low answer</th></tr>{rows}</table>
<div class="rules"><div class="r"><b>One question, then stop</b>Ask the core question and one open follow-up. Short surveys get answered.</div>
<div class="r"><b>Answer on the record</b>Save every answer to the Account, Case or Opportunity that triggered it.</div>
<div class="r"><b>Owner in 48 hours</b>A low answer opens a follow-up task with a named owner and a due date.</div></div>
<div class="cta"><p><b>Run these six questions inside Salesforce</b>Ready-made templates, automatic sends and follow-up tasks, 100% native. 5-star customer reviews on AgentExchange.<br><a class="btn" href="{LIST}">Start your 15-day free trial</a></p>{brandprint.qr_card(LIST, 70)}</div>
<div class="ft">{brandprint.signoff(SITE, LIST)}</div></div></body></html>"""
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1920,"height":1080})
        pg.set_content(cover); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(ROOT,"files/newsletter/covers/issue-02-journey.png"))
        pg = b.new_page(viewport={"width":816,"height":1056}, device_scale_factor=1.5)
        pg.set_content(gift); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        print(pg.evaluate(brandprint.CHECK))
        pg.screenshot(path="/tmp/claude-0/-home-claude/203716e7-6d8f-5fcc-8a14-2272193b2ae2/scratchpad/gift.png")
        pg.pdf(path=os.path.join(ROOT,"files/newsletter/gifts/issue-02-journey-question-bank.pdf"), width="8.5in", height="11in", print_background=True)
        b.close()
