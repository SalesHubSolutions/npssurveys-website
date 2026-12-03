"""Release notes 2.7 (Loop brand, US Letter), for the in-app Release notes page (static resource ReleaseNotes in the
2.7 package). Items come from the 2.7 source (SalesHubSolutions/NPS-Survey, feature/2.7) and the 2.6.1 fixes.
Not published on the website until 2.7 is on AppExchange."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import plexfont, brandprint
import release_notes as base

ROOT = base.ROOT
LOCK, SITE, LIST, CSS = base.LOCK, base.SITE.replace("release_notes", "release_notes_27"), base.LIST.replace("release_notes", "release_notes_27"), base.CSS

NEW = [
 ("Customers menu", "Accounts, Contacts, Deals and Cases in one place, each with what the customer last told you. Filter by at risk, not heard from in 180 days, or your own. Click a name and the customer panel opens beside the list."),
 ("One place to close the loop", "Each follow-up has one home: work it, read the full response and close it on the same record. One due date drives Days Past Due and the banner, so they always agree."),
 ("Two ready emails to the customer", "“We heard you” for the first reply, and “Here’s what we fixed” with the note your team wrote when closing. Both are branded and logged on the record’s activity timeline."),
 ("Survey delivery on the NPS Dashboard", "See where people drop off between sent, delivered, opened and completed, and why surveys did not arrive. Pro and Insights add time to answer, channels and how much of your revenue you heard from."),
 ("The customer panel, one click away", "“View CX panel” on follow-up cards and in the Feedback Inbox. Setup and My Day show which record pages still need the panel."),
 ("A cleaner Close Loop With Response", "The response screen now follows the NPS Survey look: the customer and score up top, quiet tabs, and a green check when the loop is closed."),
]
FIXED = ["The survey name shows on every follow-up, including older ones", "Survey types read as people say them (NPS, not nps)",
         "“Times the team’s usual time” only shows once there is enough history", "Card colours follow the score, not their position",
         "Closing from the response screen records the outcome and time to close", "Sample data loads every part, including NPS answers",
         "New report type: Close the Loop with Responses", "Escalations go to the owner’s manager when a follow-up is late (CX Pro)"]

def page():
    new = "".join(f'<div class="bx"><b>{t}</b><p>{d}</p></div>' for t, d in NEW)
    fx = "".join(f"<li>{x}</li>" for x in FIXED)
    cta = '<a class="cta" href="' + LIST + '">See NPS Survey CX OS</a>'
    return f"""<div class="pg"><div class="hd">{LOCK}<div class="k">Release notes</div><h1>Version 2.7</h1>
<p class="dk">Your customers, your follow-ups and your survey delivery, each in one clear place. Built on Salesforce, so your records, reports and activity timeline stay the system of record.</p></div>
<div class="bd"><div class="k2">New in 2.7</div><h2>What changed</h2><div class="it">{new}</div>
</div><div class="ft" style="align-items:flex-end;gap:.3in"><div style="flex:1"><p><b>SalesHub, LLC</b>, makers of NPS Survey &nbsp; support@saleshub.info</p>{brandprint.signoff(SITE, LIST)}</div>{cta}</div></div>
<div class="pg"><div class="bd" style="padding-top:.55in"><div class="k2" style="margin-top:0">Fixed and improved</div><h2>Also in this release</h2><ul style="columns:2;column-gap:24px">{fx}</ul>
<div class="k2">Plans</div><h2>What each plan includes</h2>
<table><tr><td>CX Lite</td><td>Customers menu (Accounts, Contacts), closing the loop, both customer emails, the delivery funnel with open, completion and comment rates.</td></tr>
<tr><td>CX Pro</td><td>Everything in Lite, plus Cases in the Customers menu, escalation to the owner’s manager, and delivery timing, channels and surveys skipped on purpose.</td></tr>
<tr><td>CX Insights</td><td>Everything in Pro, plus Deals in the Customers menu and how many of your accounts, and how much revenue, you heard from in 90 days.</td></tr></table>
<div class="k2">Upgrading</div><h2>After you upgrade</h2>
<table><tr><td>Your data</td><td>Surveys, responses and follow-ups stay in place. Older follow-ups get their survey name filled in automatically.</td></tr>
<tr><td>Record pages</td><td>Open Setup, then Settings, then Record panels, to add the customer panel to your Account, Contact, Case and Opportunity pages with Lightning App Builder.</td></tr>
<tr><td>Help</td><td>Guides: npssurveys.com/#resources. Questions: support@saleshub.info or <span style="white-space:nowrap">1 (833) 733-2468</span>.</td></tr></table>
<p class="tm">Feature availability depends on your plan, org configuration and assigned access. Salesforce and AppExchange are trademarks of Salesforce, Inc.</p></div>
<div class="ft" style="align-items:flex-end;gap:.3in"><div style="flex:1"><p><b>SalesHub, LLC</b>, makers of NPS Survey<br>support@saleshub.info &nbsp; 1 (833) 733-2468</p>{brandprint.signoff(SITE, LIST)}</div>
<div style="display:flex;flex-direction:column;align-items:center;gap:8px">{cta}</div><div style="width:1.05in">{brandprint.qr_card(LIST, 70)}</div></div></div>"""

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/NPS-Survey-CX-OS-Release-Notes-v2.7.pdf"
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.set_content(f"<html><head><style>{CSS}</style></head><body>{page()}</body></html>")
        pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300); print(pg.evaluate(brandprint.CHECK))
        pg.pdf(path=out, width="8.5in", height="11in", print_background=True); b.close()
    print(out)
