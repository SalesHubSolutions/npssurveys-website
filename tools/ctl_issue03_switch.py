"""Close the Loop issue 03 (Dec 22, 2026): the GetFeedback Direct switch issue.
Cover + gift (GetFeedback switch checklist, one Letter page)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, brandprint, newsletter_covers as nc
ROOT = nc.ROOT
LIST = "https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03"
SITE = "https://npssurveys.com/?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03"
cover = nc.cover("Close the Loop, issue 03", "GetFeedback Direct retires in 9 days", "A nine-day plan to keep your surveys, mappings and history in Salesforce.", shot="assets/product/auto-focus.webp")

WEEKS = [
 ("Days 1 to 3", "Take stock", [
   "List every active survey, who receives it and what sends it",
   "Note each Salesforce mapping: which field or record each answer writes to",
   "Export your response history to CSV before December 31",
   "Name one owner for the switch and one for low scores"]),
 ("Days 4 to 6", "Rebuild and test", [
   "Rebuild each survey from a template, keeping the question wording so trends stay comparable",
   "Re-create each trigger: Case closed, Opportunity stage, renewal date",
   "Map answers to the same Contact, Account, Case or Opportunity fields",
   "Send test surveys to your own team in a sandbox"]),
 ("Days 7 to 9", "Go live", [
   "Switch on the new surveys in production, one at a time",
   "Turn on follow-ups: every low score gets an owner and a due date",
   "Check the first live answers land on the right records",
   "Turn off the old surveys, then uninstall once your export is safe"]),
]
cols = "".join(f'<div class="wk"><div class="w">{w}</div><b>{t}</b>' + "".join(f'<div class="it"><i></i>{x}</div>' for x in items) + "</div>" for w, t, items in WEEKS)
gift = f"""<html><head><style>{plexfont.css()}
@page{{size:Letter;margin:0}}*{{margin:0;box-sizing:border-box}}body{{font-family:"IBM Plex Sans";color:#fff}}
.pg{{width:8.5in;height:11in;padding:.55in .55in .45in;background:linear-gradient(135deg,#002FA7 0%,#001A66 100%);position:relative;overflow:hidden;display:flex;flex-direction:column}}
.mk{{position:absolute;width:5.2in;height:5.2in;right:-2in;top:-2in;opacity:.08}}
.k{{font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5}}
h1{{font-family:"IBM Plex Serif";font-weight:600;font-size:30pt;line-height:1.08;margin:8px 0 8px}}
.lead{{font-size:12pt;line-height:1.4;color:#D6E2FF;max-width:6.4in}}
.date{{display:flex;gap:10px;margin-top:14px}}.d{{flex:1;background:rgba(255,255,255,.1);border-radius:10px;padding:9px 11px;font-size:9.5pt;line-height:1.35;color:#D6E2FF}}.d b{{display:block;font-family:"IBM Plex Serif";font-size:15pt;color:#fff}}
.weeks{{display:flex;gap:10px;margin-top:14px}}.wk{{flex:1;background:rgba(255,255,255,.07);border-radius:12px;padding:12px 12px 6px}}
.wk .w{{font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5}}.wk b{{display:block;font-family:"IBM Plex Serif";font-size:14pt;margin:2px 0 8px}}
.it{{display:flex;gap:8px;font-size:9.5pt;line-height:1.35;color:#D6E2FF;margin-bottom:9px}}.it i{{flex:none;width:11px;height:11px;border:1.5px solid #9DB4F5;border-radius:3px;margin-top:2px}}
.keep{{margin-top:12px;background:rgba(255,255,255,.1);border-radius:12px;padding:11px 13px;font-size:9.5pt;line-height:1.4;color:#D6E2FF}}.keep b{{font-family:"IBM Plex Serif";font-size:11pt;color:#fff}}
.gain{{margin-top:16px}}.gr{{display:flex;gap:10px;margin-top:7px}}.g{{flex:1;border-left:3px solid #9DB4F5;padding:2px 0 2px 11px;font-size:9.5pt;line-height:1.4;color:#D6E2FF}}.g b{{display:block;font-family:"IBM Plex Serif";font-size:11pt;color:#fff;margin-bottom:2px}}
.cta{{margin-top:auto;display:flex;align-items:center;gap:14px;background:rgba(255,255,255,.08);border-radius:14px;padding:12px 14px}}
.cta p{{flex:1;font-size:9.5pt;line-height:1.4;color:#D6E2FF}}.cta p b{{font-family:"IBM Plex Serif";font-size:11pt;color:#fff;display:block}}
.btn{{display:inline-block;margin-top:7px;background:#FFD60A;color:#0F1A3D;border-radius:99px;padding:6px 14px;font-size:10.5pt;font-weight:600;text-decoration:none}}
.ft{{margin-top:8px}}</style></head><body><div class="pg"><div class="mk">{nc.MARKW}</div>
<div class="k">Close the Loop, issue 03 · Free for readers</div>
<h1>The GetFeedback switch checklist</h1>
<p class="lead">Nine days, twelve checks. Move your surveys, your Salesforce mappings and your response history before GetFeedback Direct retires.</p>
<div class="date"><div class="d"><b>December 31, 2026</b>GetFeedback Direct retires. Surveys stop collecting answers and Salesforce mappings stop working.</div>
<div class="d"><b>Export first, today</b>Your response history is the one thing you cannot rebuild. Download it before anything else.</div></div>
<div class="weeks">{cols}</div>
<div class="keep"><b>What to keep the same.</b> Question wording, scales (0 to 10 for NPS, 1 to 5 for CSAT) and the records answers write to. Change these and your before and after scores stop being comparable.</div>
<div class="gain"><div class="k">What you gain when you switch</div><div class="gr">
<div class="g"><b>Close the Loop</b>Every low score opens a follow-up with an owner and a due date, so no unhappy customer waits.</div>
<div class="g"><b>Answers on the record</b>Scores and comments show on the Account, Contact, Case and Opportunity your team already works in.</div>
<div class="g"><b>Alerts where you work</b>Low scores can alert the team in Slack or Teams. Data never leaves Salesforce.</div></div></div>
<div class="cta"><p><b>Switch before December 31 and we move your surveys free</b>Plus your first month of CX OS Insights free. 100% native to Salesforce, rated 5.0 on AppExchange.<br><a class="btn" href="https://npssurveys.com/?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03#switch">Plan your switch</a></p>{brandprint.qr_card(LIST, 70)}</div>
<div class="ft">{brandprint.signoff(SITE, LIST)}</div></div></body></html>"""
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1920,"height":1080})
        pg.set_content(cover); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(ROOT,"files/newsletter/covers/issue-03-getfeedback.png"))
        pg = b.new_page(viewport={"width":816,"height":1056}, device_scale_factor=1.5)
        pg.set_content(gift); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        print(pg.evaluate(brandprint.CHECK))
        pg.screenshot(path="/tmp/claude-0/-home-claude/e8a84e6b-c97c-5f1e-ac89-4c51998efe1a/scratchpad/gift-switch.png")
        pg.pdf(path=os.path.join(ROOT,"files/newsletter/gifts/issue-03-getfeedback-switch-checklist.pdf"), width="8.5in", height="11in", print_background=True)
        b.close()
