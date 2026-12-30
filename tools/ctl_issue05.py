"""Close the Loop issue 05 (Jan 5, 2027): your 2027 CX roadmap on one page.
Cover + gift (the one-page CX roadmap planner: quarter by quarter, listen, act, measure, expand; one Letter page)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, brandprint, newsletter_covers as nc
ROOT = nc.ROOT
SP = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
LIST = "https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue05"
SITE = "https://npssurveys.com/?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue05"
cover = nc.cover("Close the Loop, issue 05", "Your 2027 CX roadmap on one page", "Listen, act, measure, expand. One stage per quarter, one goal each, one line that says done.", shot="assets/product/act-focus.webp")
ICONS = {"Q1": '<path d="M3 10v4M7 7v10M11 4v16M15 8v8M19 11v2"/>',
         "Q2": '<path d="M4 12l5 5L20 6"/>',
         "Q3": '<path d="M4 20V10M10 20V4M16 20v-7M2 20h20"/>',
         "Q4": '<path d="M12 3v18M3 12h18"/><circle cx="12" cy="12" r="9"/>'}
Q = [
 ("Q1", "Listen", "Ask fewer questions, at the right moments",
  ["Pick three journey moments that matter most", "One short survey per moment: the score and why", "Every answer lands on the Contact and Account"],
  "Every answer is on a Salesforce record, not in a spreadsheet."),
 ("Q2", "Act", "Close the loop on every low score",
  ["Every low score gets a named owner", "Set a response time and route alerts to Slack or Teams", "Tell the customer what you changed"],
  "Every low score has an owner within one business day."),
 ("Q3", "Measure", "Prove it changed something",
  ["Track closed-loop rate and time to first response", "Compare renewals: followed up vs. not", "Show one chart to leadership"],
  "Leadership has seen one chart linking follow-up to retention."),
 ("Q4", "Expand", "Take what works to the next audience",
  ["Add one channel: employees, reviews or a new unit", "Invite promoters to give a referral or review", "Write the 2028 plan from what customers said"],
  "Next year's roadmap is built from this year's feedback."),
]
def row(q, stage, goal, moves, done):
    m = "".join(f'<li><i></i>{x}</li>' for x in moves)
    last = ' last' if q == "Q4" else ''
    return (f'<div class="q{last}"><div class="qh"><span class="ic"><svg viewBox="0 0 24 24">{ICONS[q]}</svg></span><div><em>{q}</em><b>{stage}</b></div></div>'
            f'<div class="qg"><b>{goal}</b><ul>{m}</ul></div>'
            f'<div class="qd"><span>Done when</span>{done}<div class="ow"><span>Owner</span><u></u></div></div></div>')
rows = "".join(row(*x) for x in Q)
gift = f"""<html><head><style>{plexfont.css()}
@page{{size:Letter;margin:0}}*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:"IBM Plex Sans";color:#fff}}
.pg{{width:8.5in;height:11in;padding:.55in .55in .45in;background:linear-gradient(135deg,#002FA7 0%,#001A66 100%);position:relative;overflow:hidden;display:flex;flex-direction:column}}
.mk{{position:absolute;width:5.2in;height:5.2in;right:-2in;top:-2in;opacity:.08}}
.k{{font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5}}
h1{{font-family:"IBM Plex Serif";font-weight:600;font-size:30pt;line-height:1.08;margin:8px 0 8px}}
.lead{{font-size:12pt;line-height:1.4;color:#D6E2FF;max-width:6.5in}}
.yr{{display:flex;gap:8px;margin-top:14px;align-items:stretch}}.yr div{{flex:1;background:rgba(255,255,255,.07);border-radius:10px;padding:8px 10px;font-size:8pt;color:#D6E2FF;line-height:1.4}}.yr b{{display:block;font-family:"IBM Plex Serif";font-size:11pt;color:#fff}}.yr u{{display:block;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.35);height:14px}}
.q{{display:grid;grid-template-columns:1.4in 1fr 1.85in;gap:12px;background:rgba(255,255,255,.07);border-radius:12px;padding:10px 12px;margin-top:8px;border-left:3px solid #4A78FF}}
.q.last{{border-left-color:#267A72}}
.qh{{display:flex;gap:8px;align-items:center}}.qh em{{display:block;font-style:normal;font-size:7.5pt;font-weight:600;letter-spacing:.08em;color:#9DB4F5}}.qh b{{display:block;font-family:"IBM Plex Serif";font-size:16pt;line-height:1.1}}
.ic{{display:flex;flex:none;width:30px;height:30px;border-radius:50%;background:rgba(157,180,245,.18);align-items:center;justify-content:center}}.ic svg{{width:17px;height:17px;fill:none;stroke:#D6E2FF;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}}
.q.last .ic{{background:rgba(38,122,114,.35)}}
.qg b{{display:block;font-family:"IBM Plex Serif";font-size:11pt;margin-bottom:4px}}.qg ul{{list-style:none}}.qg li{{font-size:9.5pt;line-height:1.45;color:#D6E2FF;display:flex;gap:7px;align-items:center}}.qg li i{{flex:none;width:11px;height:11px;border:1.5px solid #9DB4F5;border-radius:3px}}
.qd{{font-size:9.5pt;line-height:1.4;color:#fff;background:rgba(0,10,60,.28);border-radius:10px;padding:8px 10px}}.qd span{{display:block;font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5;margin-bottom:2px}}
.ow{{margin-top:6px;display:flex;gap:6px;align-items:flex-end}}.ow span{{margin:0}}.ow u{{flex:1;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.35);height:12px}}
.rule{{margin-top:10px;border-left:3px solid #9DB4F5;background:rgba(255,255,255,.12);border-radius:12px;padding:9px 13px;font-size:9.5pt;line-height:1.4;color:#D6E2FF}}.rule b{{font-family:"IBM Plex Serif";font-size:11pt;color:#fff}}
.cta{{margin-top:auto;display:flex;align-items:center;gap:14px;background:rgba(255,255,255,.08);border-radius:14px;padding:12px 14px}}
.cta p{{flex:1;font-size:9.5pt;line-height:1.4;color:#D6E2FF}}.cta p b{{font-family:"IBM Plex Serif";font-size:11pt;color:#fff;display:block}}
.btn{{display:inline-block;margin-top:7px;background:#FFD60A;color:#0F1A3D;border-radius:99px;padding:6px 14px;font-size:10.5pt;font-weight:600;text-decoration:none}}
.ft{{margin-top:8px}}</style></head><body><div class="pg"><div class="mk">{nc.MARKW}</div>
<div class="k">Close the Loop, issue 05 · Free for readers</div>
<h1>Your 2027 CX roadmap</h1>
<p class="lead">One stage per quarter, in the order value arrives: listen, act, measure, expand. Fill in the blanks, put a name on each quarter and pin it where your team can see it.</p>
<div class="yr"><div><b>Our one goal for 2027</b><u></u></div><div><b>The number we will move</b><u></u></div><div><b>Executive sponsor</b><u></u></div></div>
{rows}
<div class="rule"><b>The one-page rule.</b> Three moves per quarter, no more. If a new idea comes up, it waits for the next quarter or replaces a move. Each stage pays for the next.</div>
<div class="cta"><p><b>Run all four stages inside Salesforce</b>NPS Survey CX OS sends the surveys, routes every low score to an owner in Slack or Teams, and reports on it in your org. 100% native, rated 5.0 on AppExchange.<br><a class="btn" href="{LIST}">Start your 15-day free trial</a></p>{brandprint.qr_card(LIST, 70)}</div>
<div class="ft">{brandprint.signoff(SITE, LIST)}</div></div></body></html>"""
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1920,"height":1080})
        pg.set_content(cover); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(ROOT,"files/newsletter/covers/issue-05-cx-roadmap.png"))
        pg = b.new_page(viewport={"width":816,"height":1056}, device_scale_factor=1.5)
        pg.set_content(gift); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        print(pg.evaluate(brandprint.CHECK))
        pg.screenshot(path=os.path.join(SP,"gift.png"))
        pg.pdf(path=os.path.join(ROOT,"files/newsletter/gifts/issue-05-cx-roadmap-2027.pdf"), width="8.5in", height="11in", print_background=True)
        b.close()
