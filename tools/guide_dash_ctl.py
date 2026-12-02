"""Customer guide: Dashboards, Responses and Close the Loop (NPS Survey CX OS 2.6).
Cover reuses the approved guide cover (doc_rebrand.cover_pdf); interior pages are rendered here.
Output: files/docs/NPS-Survey-CX-OS-Dashboards-Responses-Close-the-Loop-Guide.pdf"""
import os, sys, base64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, fitz, brandprint, doc_rebrand
from playwright.sync_api import sync_playwright

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SH = "/home/claude/docs26/shots/"
OUT = os.path.join(ROOT, "files/docs/NPS-Survey-CX-OS-Dashboards-Responses-Close-the-Loop-Guide.pdf")
TITLE = "Dashboards, Responses and Close the Loop"
DEMO = "https://www.npssurveys.com/?utm_source=guide&utm_medium=pdf&utm_campaign=dash_ctl_guide#demo"
LIST = "https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&utm_source=guide_cover"
SITE = "https://www.npssurveys.com/?utm_source=guide&utm_medium=pdf&utm_campaign=dash_ctl_guide"
MARK = open(os.path.join(ROOT, "brand/logo-kit/svg/nps-survey-mark-white.svg")).read()

def img(name):
    return "data:image/png;base64," + base64.b64encode(open(SH + name, "rb").read()).decode()

def fig(name, cap=None):
    c = f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure><img src="{img(name)}">{c}</figure>'

def steps(items):
    return '<ol class="st">' + "".join(f'<li><b>{a}</b> {b}</li>' for a, b in items) + '</ol>'

CSS = plexfont.css() + """
*{margin:0;padding:0;box-sizing:border-box}
@page{size:8.5in 11in;margin:0}
body{font-family:"IBM Plex Sans";color:#0F1A3D;-webkit-print-color-adjust:exact}
.pg{width:8.5in;height:11in;padding:.55in .7in .5in;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}
.top{display:flex;justify-content:space-between;align-items:center;font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#002FA7;padding-bottom:9pt;border-bottom:1.5pt solid #002FA7;margin-bottom:16pt}
.top span:last-child{color:#5A6787;font-weight:500}
h2{font-family:"IBM Plex Serif";font-weight:600;font-size:21pt;line-height:1.12;letter-spacing:-.01em;margin-bottom:6pt}
.lead{font-size:10.5pt;line-height:1.5;color:#3A4566;margin-bottom:12pt;max-width:6.4in}
figure{margin:0 0 10pt}
figure img{width:100%;display:block;border:1pt solid #D6DEF0;border-radius:5pt}
figcaption{font-size:8pt;color:#5A6787;margin-top:4pt}
.st{list-style:none;counter-reset:s;margin:2pt 0 10pt}
.st li{counter-increment:s;position:relative;padding-left:20pt;font-size:9.6pt;line-height:1.45;margin-bottom:5pt;color:#2A3552}
.st li::before{content:counter(s);position:absolute;left:0;top:1pt;width:13pt;height:13pt;border-radius:50%;background:#002FA7;color:#fff;font-size:7.5pt;font-weight:600;display:flex;align-items:center;justify-content:center}
.st b{color:#0F1A3D;font-weight:600}
.tip{background:#EEF2FC;border-radius:5pt;padding:8pt 11pt;font-size:9.2pt;line-height:1.45;color:#1D2A55;margin-bottom:10pt}
.tip b{color:#002FA7}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14pt}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:7.5pt;color:#7A86A6;padding-top:8pt;border-top:.5pt solid #D6DEF0}
.foot span{display:flex;align-items:center}
.foot a{color:#002FA7;font-weight:600;text-decoration:none}
.foot i{display:inline-block;width:3pt;height:3pt;border-radius:50%;background:#C3CCE0;margin:0 7pt}
.foot b{color:#0F1A3D;font-weight:600;margin-left:14pt;padding-left:14pt;border-left:.5pt solid #D6DEF0}
.toc{margin:8pt 0 14pt}
.toc div{display:flex;align-items:baseline;gap:10pt;padding:9pt 0;border-bottom:.5pt solid #D6DEF0}
.toc .n{font-family:"IBM Plex Serif";font-weight:600;font-size:18pt;color:#002FA7;width:26pt}
.toc .t{font-weight:600;font-size:11pt}
.toc .d{font-size:9.2pt;color:#5A6787}
.toc .p{margin-left:auto;font-size:9pt;color:#5A6787}
.back{background:#002FA7;color:#fff;padding:.78in .83in .7in}
.back .bk{margin-top:auto;margin-bottom:auto;padding-top:.4in}
.back h2{color:#fff;font-size:30pt;line-height:1.08;max-width:5.4in;margin:8pt 0 12pt}
.back .lead{color:#D6E2FF;font-size:12pt;max-width:5.2in;margin-bottom:20pt}
.back a{color:#fff;text-decoration:none}
.kk{font-size:7pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9FB4EA}
.cta{display:flex;align-items:center;gap:14pt;margin-bottom:30pt}
.cta span{font-size:9pt;color:#C9D5F2}
.btn{display:inline-block;background:#FFD60A;color:#0F1A3D!important;font-weight:600;font-size:10.5pt;padding:10pt 20pt;border-radius:8pt}
.two{display:grid;grid-template-columns:1fr 1fr;gap:16pt}
.card{background:rgba(255,255,255,.06);border:.75pt solid rgba(255,255,255,.2);border-radius:8pt;padding:14pt 16pt;display:flex;flex-direction:column}
.card ul{list-style:none;margin-top:8pt}
.card li{font-size:9pt;line-height:1.55;color:#fff;padding-left:12pt;position:relative}
.card li::before{content:"";position:absolute;left:0;top:6pt;width:5pt;height:5pt;border-radius:50%;background:#9FB4EA}
.card .more{margin-top:auto;padding-top:8pt;font-size:9pt;color:#C9D5F2!important;border-top:.5pt solid rgba(255,255,255,.18)}
.card ul{margin-bottom:10pt}
.mk{position:absolute;right:-1.3in;top:-1in;width:4.2in;height:4.2in;opacity:.10}
.mk svg{width:100%;height:100%}
"""

def page(n, part, title, lead, body):
    return f"""<div class="pg"><div class="top"><span>{part}</span><span>NPS Survey CX OS 2.6</span></div>
<h2>{title}</h2><p class="lead">{lead}</p>{body}
<div class="foot"><span>{TITLE}</span><span><a href="{SITE}">npssurveys.com</a><i></i>support@saleshub.info<i></i>1 (833) 733-2468<b>{n}</b></span></div></div>"""

P = []
P.append(f"""<div class="pg"><div class="top"><span>Start here</span><span>NPS Survey CX OS 2.6</span></div>
<h2>Three screens, one loop</h2>
<p class="lead">Your team works in three places. The NPS Dashboard tells you how customers feel. Each response shows what one customer said. Close the Loop makes sure every unhappy customer hears back from a person, on time. This guide walks through all three in about ten minutes.</p>
<div class="toc">
<div><span class="n">1</span><span><span class="t">The NPS Dashboard</span><br><span class="d">Filters, the two dials, drivers, delivery, accounts, contacts and comments</span></span><span class="p">3</span></div>
<div><span class="n">2</span><span><span class="t">Responses</span><br><span class="d">One customer's answers, the survey behind them and the follow-up</span></span><span class="p">7</span></div>
<div><span class="n">3</span><span><span class="t">Close the Loop</span><br><span class="d">The board, the loop record and how to close a loop</span></span><span class="p">8</span></div>
</div>
<div class="tip"><b>One dashboard per survey.</b> Every view in this guide can be narrowed to a single survey. Pick it in the Survey Form filter at the top of the NPS Dashboard, and every dial, chart and list below follows.</div>
<div class="tip"><b>Where to find them.</b> Open the NPS Survey CX OS app in Salesforce. The NPS Dashboard and Close the Loop are tabs in the app menu. A response opens from any comment, account or loop record.</div>
<div class="foot"><span>{TITLE}</span><span><a href="{SITE}">npssurveys.com</a><i></i>support@saleshub.info<i></i>1 (833) 733-2468<b>2</b></span></div></div>""")

P.append(page(3, "Part 1  The NPS Dashboard", "Set the filters, then read the two dials",
 "Start at the top. The filters decide what everything else on the page counts, so set them first.",
 fig("d0_filters.png", "Filters: time period, account, contact and survey form. Executive report creates a branded PDF for leadership.") +
 fig("d1_gauges.png") +
 steps([("Net Promoter Score.", "The share of promoters (9 or 10) minus the share of detractors (0 to 6). It runs from -100 to +100. Above zero means more fans than critics."),
        ("Response rate.", "Completed surveys as a share of delivered surveys, shown against a 25% benchmark. A low rate means you are hearing from too few customers to trust the score.")])))

P.append(page(4, "Part 1  The NPS Dashboard", "See who answered, and what drives the score",
 "Under the dials, the counts explain the number and the drivers explain the why.",
 fig("d2_counts.png", "Promoters, passives and detractors behind the score, and delivered, completed and unanswered surveys behind the response rate.") +
 fig("d3_drivers.png", "What drives loyalty: each topic split into promoters, passives and detractors. Delivery: uploaded, failed and delivered surveys.") +
 steps([("Read the drivers from the bottom of the bar.", "A topic with a long red end is costing you promoters. Fix that one first."),
        ("Check delivery before the score.", "If failures are high, fix email addresses before reading too much into the results.")])))

P.append(page(5, "Part 1  The NPS Dashboard", "Drill into accounts and contacts",
 "The same picture, one level down. Use it before a renewal call or a quarterly business review.",
 fig("d4_acct.png", "Accounts: how many were surveyed and answered, NPS by account, and that account's open and closed loops.") +
 fig("d5_contact.png", "Contacts: the same view per person, so you know exactly who to call.") +
 '<div class="tip"><b>Tip.</b> Type an account name in the Search Account filter to see that customer alone: score, answers and open follow-ups on one page.</div>'))

P.append(page(6, "Part 1  The NPS Dashboard", "Read what customers said",
 "Every comment, grouped by account and contact, with the score next to it. Filter to promoters, passives or detractors with the pills at the top.",
 fig("d7_said_list.png", "What customers said, grouped by account. The pills filter by group; the numbers show how many answers each holds.") +
 fig("d9_said_top.png", "Open an account, then a contact, to read each of their comments with its score and date.") +
 steps([("Start with detractors.", "Click the red Detractors pill. These are the customers most likely to leave."),
        ("Open the comment.", "Each comment links to the full response, where you can start or close the loop.")])))

P.append(page(7, "Part 2  Responses", "One customer, everything in one place",
 "Close Loop With Response opens a single response: who answered, what they said, the survey behind it and what the team did about it.",
 fig("w0_response_details.png", "Response Details: the score, the comment, every answer on the survey and the contact's details.") +
 fig("w5_overview_v2.png", "Survey Overview: which survey this answer came from, for which account and contact.") +
 steps([("Response Details", "shows the comment and all answers, plus 'How we closed the loop' once someone records it."),
        ("Survey Overview", "names the survey form, account and contact behind the answer."),
        ("Close The Loop", "is where you write what you did and close it. See page 10.")])))

P.append(page(8, "Part 3  Close the Loop", "The board: every follow-up, by status",
 "Every unhappy answer opens a loop with an owner and a due time. The board shows them all, so nothing waits in silence.",
 fig("c0_board_top_v2.png", "Time to close, closed on time and closing rate for your team. Switch between Everyone, Mine and Unassigned.") +
 fig("c1_board_filters_v2.png", "Search, filter by priority or past due, and work from Open to Closed.") +
 steps([("Open", "means nobody has reached the customer yet. Past due loops show in red with how late they are."),
        ("In progress", "means the customer has been contacted or the fix is under way."),
        ("Closed", "means the customer heard back and the outcome is recorded.")])))

P.append(page(9, "Part 3  Close the Loop", "Inside a loop record",
 "Open any card to see the whole story: how long the customer has waited, what is at stake and what they said.",
 fig("r0_cl_record_top_v2.png", "The status path, the due-time banner, time open against the target, the team's usual time to close, revenue at risk and the customer's score.") +
 fig("r1_cl_record_fields_v2.png", "The customer's comment and themes, a link to the survey answer, and the owner, priority, response and survey form.") +
 '<div class="tip"><b>Actions at the top right.</b> Log outreach records a call or meeting. Email customer writes to them from Salesforce. Close the loop records the outcome.</div>'))

P.append(page(10, "Part 3  Close the Loop", "Close a loop in under a minute",
 "When the customer has heard back, write down what happened. That note is what your team, and your leadership, will see later.",
 fig("w4_ctl_form.png", "Close The Loop tab on the response: write what you did, then click Close The Loop.") +
 steps([("Reach the customer.", "Call or email them, ideally within the target time shown on the loop."),
        ("Record what you did.", "On the Close The Loop tab, write a short note: what they told you and what was fixed."),
        ("Click Close The Loop.", "The loop moves to Closed, the board and dashboard update, and the note appears under 'How we closed the loop'.")]) +
 '<div class="tip"><b>A ten-minute daily routine.</b> Open the board, filter to Past due only, and work from the top. Then glance at the dashboard dials once a week with the filters set to your survey.</div>'))

BACK = f"""<div class="pg back"><div class="mk">{MARK}</div>
<div class="top" style="color:#C9D5F2;border-color:rgba(255,255,255,.35);margin-bottom:0"><span>We're here to help</span><span style="color:#C9D5F2">NPS Survey CX OS 2.6</span></div>
<div class="bk">
<div class="kk">Free walkthrough</div>
<h2>Want a walkthrough on your own data?</h2>
<p class="lead">We'll go through your dashboard, your responses and your open loops with you and your admin, in 30 minutes, at a time that suits you.</p>
<div class="cta"><a class="btn" href="{DEMO}">Book a walkthrough</a><span>30 minutes, free of charge</span></div>
<div class="two">
<div class="card"><div class="kk">What we'll cover</div><ul><li>Your dashboard and filters</li><li>The responses that need you today</li><li>Your open and past-due loops</li></ul><a class="more" href="{DEMO}">npssurveys.com/#demo</a></div>
<div class="card"><div class="kk">More guides</div><ul><li>Getting started</li><li>Configuration and installation</li><li>Release notes for every version</li></ul><a class="more" href="https://www.npssurveys.com/resources/?utm_source=guide&utm_medium=pdf">npssurveys.com/resources</a></div>
</div></div>
{brandprint.cover_band("1853 Piedmont Rd NE, Suite 301", "Marietta, GA 30066", SITE, LIST, first_label="SalesHub, LLC")}</div>"""

def cover():
    LOCK = open(os.path.join(ROOT, "brand/logo-kit/svg/nps-survey-logo-white.svg")).read()
    html = f"""<html><head><style>{doc_rebrand.CSS}
.p{{width:8.5in;height:11in;padding:.78in .83in .7in}} .p svg.lk{{height:40pt}} .k{{font-size:7.5pt}}
h1{{font-size:30pt;margin-top:10pt;max-width:440pt}} .s{{font-size:12pt;margin-top:14pt;max-width:420pt}}
.hero{{right:-150pt;top:-110pt;width:430pt;height:430pt}}</style></head>
<body><div class="p"><div class="hero">{doc_rebrand.MARKW}</div>{LOCK.replace('<svg', '<svg class="lk"', 1)}
<div><div class="k">Customer guide</div><h1>{TITLE}</h1><p class="s">Read your NPS Dashboard, open any response, and make sure every unhappy customer hears back on time.</p></div>
{brandprint.cover_band("For CX leaders and admins", "Version 2.6, December 2026", SITE, LIST)}</div></body></html>"""
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.set_content(html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
        data = pg.pdf(width="8.5in", height="11in", print_background=True, prefer_css_page_size=True, margin={"top":"0","right":"0","bottom":"0","left":"0"}, page_ranges="1"); b.close()
    return fitz.open("pdf", data)

def main():
    html = f"<html><head><style>{CSS}</style></head><body>{''.join(P)}{BACK}</body></html>"
    open("/tmp/guide_dash_ctl.html", "w").write(html)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(); pg.set_content(html); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        data = pg.pdf(width="8.5in", height="11in", print_background=True, prefer_css_page_size=True, margin={"top":"0","right":"0","bottom":"0","left":"0"}); b.close()
    inner = fitz.open("pdf", data)
    cov = cover()
    out = fitz.open(); out.insert_pdf(cov); out.insert_pdf(inner)
    out.set_metadata({"title": f"NPS Survey CX OS: {TITLE}", "author": "SalesHub, LLC", "subject": "Customer guide, version 2.6"})
    out.save(OUT, garbage=4, deflate=True)
    print(OUT, out.page_count, os.path.getsize(OUT))

if __name__ == "__main__":
    main()
