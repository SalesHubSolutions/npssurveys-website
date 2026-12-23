"""Close the Loop issue 04 (Dec 29, 2026): silent churn. Built from social/drafts/silent-churn/article.md.
Cover + gift (the silent account sweep worksheet, one Letter page)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, brandprint, newsletter_covers as nc
ROOT = nc.ROOT
SP = sys.argv[1] if len(sys.argv) > 1 else "/tmp"
LIST = "https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue04"
SITE = "https://npssurveys.com/?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue04"
cover = nc.cover("Close the Loop, issue 04", "Your unhappiest customers never fill out the survey", "Six silent signals already in Salesforce, and a weekly sweep to catch them before renewal.", shot="assets/product/account-focus.webp")
SIG = [
 ("01", "No survey answer", "Contact", "Asked twice in 90 days, answered neither time"),
 ("02", "Case reopened", "Case", "Status went back to open after it was closed"),
 ("03", "Slow case", "Case", "Open past your promised response time with no customer update"),
 ("04", "Champion gone", "Contact", "Main contact left the company or changed role"),
 ("05", "Renewal soon", "Opportunity", "Renewal closes inside 90 days and no meeting is booked"),
 ("06", "Gone dark", "Activity", "No reply to anyone on your team in 30 days"),
]
rows = "".join(f'<tr><td class="n">{n}</td><td><b>{s}</b><span>{o}</span></td><td>{r}</td><td class="bx"><i></i></td></tr>' for n, s, o, r in SIG)
STEPS = [("Build one report", "Accounts with two or more signals. Start with renewals, reopened or slow Cases and quiet Contacts."),
         ("Sort by revenue", "Give the top ten accounts a named owner by Friday."),
         ("Call, do not survey", "Ask one question: \u201cWhat would make working with us easier?\u201d"),
         ("Close the loop", "Log the answer on the Account, fix one thing, tell the customer what changed.")]
steps = "".join(f'<div class="st"><em>{i+1}</em><b>{t}</b>{d}</div>' for i, (t, d) in enumerate(STEPS))
gift = f"""<html><head><style>{plexfont.css()}
@page{{size:Letter;margin:0}}*{{margin:0;box-sizing:border-box}}body{{font-family:"IBM Plex Sans";color:#fff}}
.pg{{width:8.5in;height:11in;padding:.55in .55in .45in;background:linear-gradient(135deg,#002FA7 0%,#001A66 100%);position:relative;overflow:hidden;display:flex;flex-direction:column}}
.mk{{position:absolute;width:5.2in;height:5.2in;right:-2in;top:-2in;opacity:.08}}
.k{{font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5}}
h1{{font-family:"IBM Plex Serif";font-weight:600;font-size:30pt;line-height:1.08;margin:8px 0 8px}}
.lead{{font-size:12pt;line-height:1.4;color:#D6E2FF;max-width:6.4in}}
table{{width:100%;border-collapse:separate;border-spacing:0 6px;margin-top:14px;font-size:9.5pt;line-height:1.35}}
th{{text-align:left;font-size:7.5pt;font-weight:600;letter-spacing:.08em;text-transform:uppercase;color:#9DB4F5;padding:0 8px 2px}}
td{{background:rgba(255,255,255,.07);padding:9px 8px;vertical-align:middle;color:#D6E2FF}}
td:first-child{{border-radius:10px 0 0 10px}}td:last-child{{border-radius:0 10px 10px 0}}
td b{{display:block;font-family:"IBM Plex Serif";font-size:11pt;color:#fff}}td span{{display:block;font-size:8pt;color:#9DB4F5;margin-top:2px}}
td.n{{font-family:"IBM Plex Serif";font-weight:600;font-size:18pt;color:#9DB4F5;width:.45in}}
td.bx{{width:.7in;text-align:center}}td.bx i{{display:inline-block;width:14px;height:14px;border:1.5px solid #9DB4F5;border-radius:3px}}
.rule{{margin-top:8px;background:rgba(255,255,255,.12);border-radius:12px;padding:10px 13px;font-size:10pt;line-height:1.4;color:#D6E2FF}}.rule b{{font-family:"IBM Plex Serif";font-size:12pt;color:#fff}}
.sw{{margin-top:14px}}.sts{{display:flex;gap:8px;margin-top:7px}}.st{{flex:1;background:rgba(255,255,255,.07);border-radius:12px;padding:10px 11px;font-size:9pt;line-height:1.35;color:#D6E2FF}}
.st em{{display:block;font-style:normal;font-family:"IBM Plex Serif";font-weight:600;font-size:16pt;color:#9DB4F5}}.st b{{display:block;font-family:"IBM Plex Serif";font-size:11pt;color:#fff;margin:2px 0 4px}}
.log{{margin-top:12px;display:flex;gap:8px}}.lg{{flex:1;border-left:3px solid #9DB4F5;padding:2px 0 2px 10px;font-size:9pt;line-height:1.4;color:#D6E2FF}}.lg b{{display:block;color:#fff;font-size:9.5pt}}.lg u{{display:block;text-decoration:none;border-bottom:1px solid rgba(255,255,255,.35);height:16px}}
.cta{{margin-top:auto;display:flex;align-items:center;gap:14px;background:rgba(255,255,255,.08);border-radius:14px;padding:12px 14px}}
.cta p{{flex:1;font-size:9.5pt;line-height:1.4;color:#D6E2FF}}.cta p b{{font-family:"IBM Plex Serif";font-size:11pt;color:#fff;display:block}}
.btn{{display:inline-block;margin-top:7px;background:#FFD60A;color:#0F1A3D;border-radius:99px;padding:6px 14px;font-size:10.5pt;font-weight:600;text-decoration:none}}
.ft{{margin-top:8px}}</style></head><body><div class="pg"><div class="mk">{nc.MARKW}</div>
<div class="k">Close the Loop, issue 04 · Free for readers</div>
<h1>The silent account sweep</h1>
<p class="lead">Six signals that a customer is leaving without saying so, where each one lives in Salesforce, and a four-step sweep to run every week.</p>
<table><tr><th></th><th>Signal and object</th><th>What to look for</th><th>This account</th></tr>{rows}</table>
<div class="rule"><b>The rule: two or more signals means a call this week.</b> Any one signal is noise. Two on the same account is a customer who needs a person, not another survey.</div>
<div class="sw"><div class="k">The weekly sweep</div><div class="sts">{steps}</div></div>
<div class="log"><div class="lg"><b>Account</b><u></u></div><div class="lg"><b>Owner</b><u></u></div><div class="lg"><b>Called on</b><u></u></div><div class="lg"><b>What we changed</b><u></u></div></div>
<div class="cta"><p><b>Let Iris run the sweep for you</b>The AI customer success agent in NPS Survey CX OS watches all six signals, opens a follow-up with an owner and alerts the team in Slack or Teams. 100% native, rated 5.0 on AppExchange.<br><a class="btn" href="{LIST}">Start your 15-day free trial</a></p>{brandprint.qr_card(LIST, 70)}</div>
<div class="ft">{brandprint.signoff(SITE, LIST)}</div></div></body></html>"""
if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1920,"height":1080})
        pg.set_content(cover); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        pg.screenshot(path=os.path.join(ROOT,"files/newsletter/covers/issue-04-silent-churn.png"))
        pg = b.new_page(viewport={"width":816,"height":1056}, device_scale_factor=1.5)
        pg.set_content(gift); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        print(pg.evaluate(brandprint.CHECK))
        pg.screenshot(path=os.path.join(SP,"gift.png"))
        pg.pdf(path=os.path.join(ROOT,"files/newsletter/gifts/issue-04-silent-account-sweep.pdf"), width="8.5in", height="11in", print_background=True)
        b.close()
