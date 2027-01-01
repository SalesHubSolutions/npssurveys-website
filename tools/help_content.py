# Help Center content for npssurveys.com/help/  (source of truth: built by tools/build_help.py)
# Facts come from the 2.6 guides in /files/docs (Getting Started, Configuration Resource Pack,
# Dashboards/Responses/Close the Loop, Survey Scheduler & Reminders) and /install/.
# Each article: slug, topic, kind (fix | howto), title, summary, keywords, minutes, img, body (HTML).

APPX = "https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e"

TOPICS = [
    ("start", "Get started", "Install, set up and send your first survey.", "M12 3v12m0 0-4-4m4 4 4-4M5 21h14"),
    ("surveys", "Surveys and sending", "Survey links, email delivery and submissions.", "M4 6h16v12H4zM4 7l8 6 8-6"),
    ("automation", "Automation and reminders", "Scheduled sends, triggers and reminders.", "M12 7v5l3 2M21 12a9 9 0 1 1-9-9"),
    ("analytics", "Dashboards and reports", "Read NPS, responses and reports.", "M5 20V10m7 10V4m7 16v-7"),
    ("loop", "Close the Loop", "Follow up with every unhappy customer.", "M20 12a8 8 0 1 1-3-6.2M20 4v5h-5"),
    ("admin", "Admin, access and plans", "Users, roles, licenses, trials and upgrades.", "M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"),
]

ARTICLES = [
# ------------------------------------------------------------------ GET STARTED
dict(slug="install-fails-feed-tracking", topic="start", kind="fix", minutes=2, img=None,
 title="Install fails: “feedLayout is not supported for this layout”",
 summary="The most common install error. Turn on Feed Tracking for Cases, then install again.",
 keywords="install failed error feedlayout case layout feed tracking package installation",
 body="""
<div class="sym"><b>You see</b><p>“Layout(Case-Case Layout) feedLayout is not supported for this layout” and the install stops.</p></div>
<h2 id="why">Why it happens</h2>
<p>NPS Survey CX OS adds survey activity to the Case feed, so Salesforce needs Feed Tracking switched on for Cases before it can install the package. Nothing in your org was changed by the failed attempt.</p>
<h2 id="fix">Fix it</h2>
<ol class="steps">
<li>In Salesforce, open <b>Setup</b>.</li>
<li>In Quick Find, type <b>Feed Tracking</b> and open it.</li>
<li>Select <b>Case</b> in the object list.</li>
<li>Tick <b>Enable Feed Tracking</b> and click <b>Save</b>.</li>
<li>Run the install again from the <a href="/install/#install">install links</a> or the AppExchange listing.</li>
</ol>
<div class="ok"><b>Check it worked</b><p>The install finishes in a few minutes. If Salesforce says it is taking a while, you get an email when it is done.</p></div>
"""),

dict(slug="before-you-install", topic="start", kind="howto", minutes=3, img=None,
 title="Before you install: the 2-minute checklist",
 summary="What your org needs, who should install, and why sandbox first.",
 keywords="requirements edition lightning system administrator sandbox production prerequisites checklist",
 body="""
<h2 id="need">What you need</h2>
<ul class="checks">
<li>Salesforce Lightning Experience on Essentials, Professional, Enterprise or Unlimited Edition.</li>
<li>A System Administrator login.</li>
<li>A current version of Chrome, Edge, Firefox or Safari.</li>
<li><b>Feed Tracking turned on for Case</b> (Setup &gt; Feed Tracking &gt; Case). <a href="/help/install-fails-feed-tracking/">Why this matters</a>.</li>
</ul>
<p>People who answer your surveys don’t need a Salesforce login.</p>
<h2 id="where">Sandbox first, then production</h2>
<p>Install in a sandbox, try it with your own data, then install in production. Use the install link that matches the org you sign in to. Installing over an earlier version upgrades it and keeps your surveys and responses.</p>
<h2 id="who">Who gets access</h2>
<p><b>Install for Admins Only</b> is the safe default. You give the rest of your team access afterwards in App Access Manager. See <a href="/help/give-your-team-access/">Give your team access</a>.</p>
<h2 id="third-party">The third-party access prompt</h2>
<p>If Salesforce asks you to approve third-party access to <b>saleshub.lightning.force.com</b>, tick the box and click Continue. That is SalesHub’s own Salesforce org, used for licensing and support.</p>
<div class="ok"><b>Ready?</b><p>Follow the <a href="/install/">full install guide</a>, or start from the AppExchange listing.</p></div>
"""),

dict(slug="first-survey", topic="start", kind="howto", minutes=4, img="listen",
 title="Create and send your first survey",
 summary="From a template to a test in your own inbox, in about ten minutes.",
 keywords="first survey create template survey studio survey builder send test deploy getting started",
 body="""
<h2 id="open">1. Open the app</h2>
<p>Open the App Launcher and search for <b>NPS Survey</b>. Your admin lands on <b>Get started</b>, which walks through seven numbered steps that check themselves as you go.</p>
<h2 id="build">2. Start from a template</h2>
<ol class="steps">
<li>Go to <b>Survey Studio</b> and choose <b>New survey</b>.</li>
<li>Pick a ready-made template, such as Customer NPS or CSAT after a case. Templates come with the right questions and scoring already set.</li>
<li>Adjust the wording to your brand. Keep it short: surveys of three questions or fewer get the most answers.</li>
<li>Choose your brand tone of voice (Friendly, Professional or Formal). Every customer email follows it.</li>
</ol>
<h2 id="test">3. Send a test to yourself</h2>
<p>Send the survey to your own email first. Open it on your phone, answer it, and check that your response appears in Responses and on the NPS Dashboard.</p>
<h2 id="go">4. Go live</h2>
<p>Send it to a small group, or set it to send automatically when something happens in Salesforce, like a case closing. See <a href="/help/automation-not-sending/">Automation and reminders</a>.</p>
<div class="ok"><b>Check it worked</b><p>Your test answer shows on the dashboard with your score. A score of 0 to 6 also opens a follow-up on the Close the Loop board.</p></div>
"""),

# ------------------------------------------------------------------ SURVEYS
dict(slug="survey-link-not-opening", topic="surveys", kind="fix", minutes=4, img=None,
 title="Survey link doesn’t open, or shows “page not found”",
 summary="Check the survey site is active, the survey page address is right, and guests have access.",
 keywords="survey link not opening page not found broken link site experience site guest user formpageurl url 404 does not load",
 body="""
<div class="sym"><b>You see</b><p>A customer clicks the survey link and gets an error, a login page or “page not found”.</p></div>
<h2 id="checks">Work through these in order</h2>
<p><b>Fastest fix:</b> in the app, open <b>Setup &gt; Settings &gt; Public site</b> and press <b>Connect</b> (or <b>Check again</b>). CX OS gives the site guest user access to the survey pages and saves the address for every survey link. A new site can take a minute to publish.</p>
<p>Still not opening? Check these in order, changing one thing at a time, and test the link from a private browser window where you are not signed in.</p>
<ol class="steps">
<li><b>The survey site is active.</b> In Setup, open <b>Digital Experiences &gt; All Sites</b> and confirm your survey site is published and active.</li>
<li><b>The survey page address is right.</b> In Setup, open <b>Custom Settings &gt; SurveyFormPage &gt; Manage</b>. FormPageURL and ThankYouPageURL must match your site’s published address exactly.</li>
<li><b>Guests can open it.</b> On the site, under <b>Members</b>, the guest user has the <b>Survey Builder Guest User</b> permission set.</li>
<li><b>Public access is on.</b> The site allows public access, and the sharing rules for the survey objects are in place.</li>
</ol>
<div class="ok"><b>Check it worked</b><p>The survey opens in a private window without asking anyone to sign in, and the thank-you page shows after you submit.</p></div>
"""),

dict(slug="survey-cannot-submit", topic="surveys", kind="fix", minutes=3, img=None,
 title="Customers can open the survey but can’t submit it",
 summary="Usually a required question, a matrix rule, branching or guest access to a mapped field.",
 keywords="cannot submit survey submit button error required question matrix validation branching mapped field guest access",
 body="""
<div class="sym"><b>You see</b><p>The survey loads, but Submit does nothing or shows an error.</p></div>
<h2 id="checks">What to check</h2>
<ol class="steps">
<li><b>Required questions.</b> A required question hidden by branching can block submission. Open the survey in Survey Studio and preview every path.</li>
<li><b>Matrix rules.</b> A matrix question that requires every row, or a minimum number of answers, stops submission until it is met.</li>
<li><b>Mapped fields.</b> If an answer is mapped to a Salesforce field, the value must fit that field (length, picklist values, number format).</li>
<li><b>Guest access.</b> The site guest user needs access to the objects and fields the survey writes to. Recheck the Survey Builder Guest User permission set.</li>
</ol>
<div class="ok"><b>Check it worked</b><p>Submit a test in a private window. A new response appears in Responses within a minute.</p></div>
"""),

dict(slug="survey-emails-not-sending", topic="surveys", kind="fix", minutes=4, img="email",
 title="Survey emails aren’t being sent or received",
 summary="Check deliverability, your sender address, the recipient’s email and the template.",
 keywords="email emails not sent sending send not received deliverability organization-wide address sender spam junk template bounce",
 body="""
<div class="sym"><b>You see</b><p>A survey was due to go out, but customers say they never got it.</p></div>
<h2 id="checks">What to check</h2>
<ol class="steps">
<li><b>Deliverability.</b> In Setup, open <b>Deliverability</b> and set Access level to <b>All Email</b>. Sandboxes are set to System Email Only by default, so surveys won’t send there until you change it.</li>
<li><b>Sender address.</b> Open <b>Organization-Wide Addresses</b>. Your survey sender must be verified, and allowed for the profiles that send.</li>
<li><b>Recipient email.</b> Open the contact and confirm the email is filled in and correct. Check the NPS Dashboard’s Delivery chart for failed sends.</li>
<li><b>Template.</b> In the Email Library, confirm the template the survey uses still contains the survey link.</li>
<li><b>Spam folders.</b> Ask a recipient to check junk mail and add your sender address to their safe senders.</li>
</ol>
<div class="ok"><b>Check it worked</b><p>Send a test to yourself. It arrives within a few minutes, with a working survey link and your brand’s look.</p></div>
"""),

# ------------------------------------------------------------------ AUTOMATION
dict(slug="automation-not-sending", topic="automation", kind="fix", minutes=4, img="auto",
 title="Automation is on, but nothing sends",
 summary="Confirm a record actually qualifies, the trigger is on, and the schedule has run.",
 keywords="automation command center not sending trigger control panel conditions schedule instant send scheduled send event qualifying records",
 body="""
<div class="sym"><b>You see</b><p>The automation shows as active, but no surveys go out.</p></div>
<h2 id="checks">What to check</h2>
<ol class="steps">
<li><b>A record qualifies.</b> Open the automation in the <b>Automation Command Center</b>, go to <b>Conditions</b> and use <b>Preview Matching Records</b>. If nothing matches, the filters are too narrow or the record is missing a field the filter looks for.</li>
<li><b>The trigger is on.</b> Open the <b>Trigger Control Panel</b> and confirm the trigger for that object is enabled.</li>
<li><b>The send mode.</b> <b>Instant Send</b> goes out as soon as a record matches. <b>Scheduled Send</b> waits for the next run, then sends only to new recipients.</li>
<li><b>The recipient.</b> The matching record must link to a contact with a valid email.</li>
<li><b>Active is ticked.</b> In Basic Info, the configuration must be marked Active.</li>
</ol>
<div class="ok"><b>Check it worked</b><p>Create a test record that matches your conditions. With Instant Send, the survey arrives within minutes.</p></div>
"""),

dict(slug="reminders-not-sending", topic="automation", kind="fix", minutes=3, img=None,
 title="Reminders aren’t going to people who haven’t answered",
 summary="Reminders wait 24 hours, respect your limit and only go to people who haven’t responded.",
 keywords="reminder not sent reminders non responders 24 hours reminder limit live snapshot mode schedule",
 body="""
<h2 id="rule">How reminders decide</h2>
<p>A reminder goes out only if the person has not answered within <b>24 hours</b> of the first survey or the previous reminder. The first survey and the reminders run on separate schedules.</p>
<h2 id="checks">What to check</h2>
<ol class="steps">
<li><b>24 hours have passed</b> since the survey or the last reminder.</li>
<li><b>The reminder limit.</b> With a limit of 1, only Reminder 1 is sent. Raise the limit in the Reminders step if you want more.</li>
<li><b>Live or Snapshot mode.</b> Live applies your latest limit to everyone still eligible. Snapshot keeps the limit each person had when their first survey went out.</li>
<li><b>The reminder schedule</b> is set and active in the Reminders step.</li>
<li><b>They haven’t answered.</b> Anyone who has responded never gets a reminder.</li>
</ol>
<p>More detail is in the <a href="/files/docs/NPS-Survey-CX-OS-Survey-Scheduler-and-Reminders.pdf">Survey scheduler and reminders guide</a>.</p>
"""),

# ------------------------------------------------------------------ ANALYTICS
dict(slug="read-the-nps-dashboard", topic="analytics", kind="howto", minutes=4, img="dash",
 title="Read the NPS Dashboard in five minutes",
 summary="Set the filters, read the two dials, then the drivers, delivery and comments.",
 keywords="nps dashboard read score response rate drivers delivery filters promoters detractors passives executive report",
 body="""
<h2 id="filters">1. Set the filters first</h2>
<p>Time period, account, contact and survey form decide what everything else counts. Pick one survey in <b>Survey Form</b> to see a dashboard for that survey alone.</p>
<h2 id="dials">2. Read the two dials</h2>
<p><b>Net Promoter Score</b> is the share of promoters (9 or 10) minus the share of detractors (0 to 6), from -100 to +100. Above zero means more fans than critics.</p>
<p><b>Response rate</b> is completed surveys as a share of delivered surveys, shown against a 25% benchmark. A low rate means you are hearing from too few customers to trust the score.</p>
<h2 id="drivers">3. Find what drives the score</h2>
<p>Each topic is split into promoters, passives and detractors. A topic with a long red end is costing you promoters. Fix that one first.</p>
<h2 id="delivery">4. Check delivery before the score</h2>
<p>If failed sends are high, fix email addresses before reading too much into the results.</p>
<h2 id="comments">5. Read what customers said</h2>
<p>Click the Detractors pill to see the customers most likely to leave. Each comment opens the full response, where you can start or close the loop.</p>
<p>Need it for leadership? <b>Executive report</b> creates a branded PDF.</p>
"""),

dict(slug="dashboard-blank-or-missing", topic="analytics", kind="fix", minutes=3, img=None,
 title="Dashboard or report is blank, or someone can’t see it",
 summary="Check filters, the permission set, folder sharing and app access.",
 keywords="dashboard blank empty no data not visible report missing permission folder sharing lightning web security",
 body="""
<div class="sym"><b>You see</b><p>The NPS Dashboard shows no data, doesn’t load, or a teammate can’t find a report.</p></div>
<h2 id="checks">What to check</h2>
<ol class="steps">
<li><b>Filters.</b> A narrow time period or the wrong survey form shows nothing. Widen the period and clear the account and contact filters.</li>
<li><b>Permission set.</b> The person needs the <b>NPS Dashboard Permission Set</b> (admins also need Survey Builder Admin Permission).</li>
<li><b>App access.</b> In <b>App Access Manager</b>, confirm the person has access and a role.</li>
<li><b>Report folder sharing.</b> Share the report or dashboard folder with them as Viewer or Editor.</li>
<li><b>Still not loading?</b> If the dashboard area is empty, check Lightning Web Security in Session Settings and tell us what you see.</li>
</ol>
"""),

# ------------------------------------------------------------------ CLOSE THE LOOP
dict(slug="close-a-loop", topic="loop", kind="howto", minutes=3, img="act",
 title="Close a loop in under a minute",
 summary="Reach the customer, record what you did, and close it. Plus a ten-minute daily routine.",
 keywords="close the loop follow up detractor board open in progress closed past due log outreach email customer",
 body="""
<h2 id="board">The board</h2>
<p>Every unhappy answer opens a loop with an owner and a due time. <b>Open</b> means nobody has reached the customer yet. <b>In progress</b> means they’ve been contacted or the fix is under way. <b>Closed</b> means they heard back and the outcome is recorded. Past-due loops show how late they are.</p>
<h2 id="close">Close one</h2>
<ol class="steps">
<li><b>Reach the customer.</b> Call or email them, ideally inside the target time on the loop. Use <b>Log outreach</b> for a call or meeting, or <b>Email customer</b> to write from Salesforce.</li>
<li><b>Record what you did.</b> On the Close The Loop tab, write a short note: what they told you and what was fixed.</li>
<li><b>Click Close The Loop.</b> The loop moves to Closed, the board and dashboard update, and your note appears under “How we closed the loop”.</li>
</ol>
<div class="ok"><b>A ten-minute daily routine</b><p>Open the board, filter to Past due only, and work from the top. Once a week, glance at the dashboard dials with the filter set to your survey.</p></div>
<p>The full walkthrough is in the <a href="/files/docs/NPS-Survey-CX-OS-Dashboards-Responses-Close-the-Loop-Guide.pdf">Dashboards, Responses and Close the Loop guide</a>.</p>
"""),

dict(slug="loops-not-created", topic="loop", kind="fix", minutes=3, img=None,
 title="A low score didn’t open a follow-up",
 summary="Loops open for scores of 0 to 6. Check the queue, the score and who it was assigned to.",
 keywords="close the loop not created detractor follow up missing queue case assigned owner unassigned",
 body="""
<h2 id="rule">When a loop opens</h2>
<p>An NPS answer of 0 to 6 opens a follow-up on the Close the Loop board automatically.</p>
<h2 id="checks">What to check</h2>
<ol class="steps">
<li><b>The score.</b> A 7 or 8 is a passive, so no loop opens. Check the response.</li>
<li><b>Unassigned view.</b> On the board, switch from Mine to <b>Unassigned</b> or <b>Everyone</b>. New loops go to the follow-up queue until someone picks them up.</li>
<li><b>The queue.</b> In Setup, the <b>Case Assigned</b> queue must exist, include the Close The Loop and Response objects, and have your team as members.</li>
<li><b>The response saved.</b> Confirm the answer appears in Responses. If it doesn’t, see <a href="/help/survey-cannot-submit/">Customers can’t submit</a>.</li>
</ol>
"""),

# ------------------------------------------------------------------ ADMIN
dict(slug="cx-os-role-missing", topic="admin", kind="fix", minutes=3, img=None,
 title="“Your CX OS role cannot see part of this” or “Could not load setup”",
 summary="Your user has no CX OS role yet. Assign the CX OS Admin role in Salesforce Setup, then give your team their roles.",
 keywords="could not load setup your cx os role cannot see part of this ask a cx os admin role missing no role permission set group cx os admin get started is for cx os admins access error after upgrade",
 body="""
<div class="sym"><b>You see</b><p>“Could not load setup. Your CX OS role cannot see part of this. Ask a CX OS admin to check your role.” Or Get started says it is for CX OS admins.</p></div>
<h2 id="why">Why it happens</h2>
<p>Every CX OS user needs a <b>CX OS role</b>. A role is a Salesforce permission set group, and it decides which screens and fields the person can use. Being a Salesforce System Administrator is not enough on its own, because Salesforce does not add new app fields to profiles.</p>
<p>The person who first installs the app gets the CX OS Admin role automatically. Everyone else needs one assigned. This is most common right after an <b>upgrade</b> from an earlier version, and for an admin who did not run the install.</p>
<h2 id="fix">Fix it: give yourself CX OS Admin</h2>
<p>A Salesforce admin does this once:</p>
<ol class="steps">
<li>In Salesforce, open <b>Setup</b> and go to <b>Users</b>.</li>
<li>Open your user record.</li>
<li>Find <b>Permission Set Group Assignments</b> and click <b>Edit Assignments</b>.</li>
<li>Add <b>CX OS Admin</b> and click <b>Save</b>.</li>
<li>Refresh the app and open Setup again.</li>
</ol>
<div class="ok"><b>Check it worked</b><p>Setup opens without the error, and <b>Get started</b> shows your guided setup.</p></div>
<h2 id="team">Then give your team their roles</h2>
<p>As a CX OS admin, open <b>Get started</b> and go to <b>Your people</b>. Pick a role for each person and save. The app assigns the right group for you. The six roles are:</p>
<ul>
<li><b>CX OS Admin</b>: everything, including settings and roles.</li>
<li><b>CX OS CX Office</b> (CX lead): surveys, digital workers, journeys, email, community, close the loop and cases.</li>
<li><b>CX OS Service Agent</b>: close the loop, cases and replies to customers.</li>
<li><b>CX OS Marketer</b>: journeys, email templates and the community.</li>
<li><b>CX OS Executive</b>: dashboards and results, view only.</li>
<li><b>CX OS Analyst</b>: dashboards and reports, view only.</li>
</ul>
<h2 id="still">Still seeing it?</h2>
<p>Go to Setup &gt; <b>Permission Set Groups</b> &gt; <b>CX OS Admin</b> and check <b>Status</b>. Right after an upgrade it can show <b>Updating</b> or <b>Outdated</b>. Wait for it to finish, or click <b>Recalculate</b>, then try again. If it still fails, <a href="mailto:support@saleshub.info">email support</a> with a screenshot and we will sort it out with you.</p>
"""),

dict(slug="give-your-team-access", topic="admin", kind="howto", minutes=3, img=None,
 title="Give your team access, with the right role",
 summary="Assign each person a CX OS role in Get started, and they see the screens their job needs.",
 keywords="user access app access manager roles cx os role permission set group get started your people license assign user cannot see app team",
 body="""
<h2 id="roles">Roles out of the box</h2>
<p>Version 2.6 comes with six ready-made CX OS roles: Admin, CX Office, Service Agent, Marketer, Executive and Analyst. Each person sees the screens their job needs, nothing more. CX OS admins see everything. Everyone who uses CX OS needs a role, Salesforce admins included.</p>
<h2 id="assign">Assign roles</h2>
<ol class="steps">
<li>Make sure you have the <b>CX OS Admin</b> role yourself. If Setup or Get started shows a role error, <a href="/help/cx-os-role-missing/">give yourself CX OS Admin first</a>.</li>
<li>Open the app and go to <b>Get started</b>, then <b>Your people</b>.</li>
<li>Pick a role for each person and save. The app assigns the matching permission set group.</li>
<li>If your org uses per-user package licenses, also assign them one (Setup &gt; Installed Packages &gt; Manage Licenses).</li>
</ol>
<p>You can also assign a role in Salesforce Setup: open the user, then <b>Permission Set Group Assignments</b>, and add the CX OS group. <b>App Access Manager</b> in the app handles access to the survey builder, not CX OS roles.</p>
<div class="ok"><b>Check it worked</b><p>Ask them to open the App Launcher and search for NPS Survey. They land on the screens for their role.</p></div>
"""),

dict(slug="trial-and-plans", topic="admin", kind="howto", minutes=2, img=None,
 title="Your 15-day free trial, and choosing a plan",
 summary="Every feature is on for 15 days. Pick a plan before it ends; nothing to reinstall.",
 keywords="free trial 15 days expire plan pricing buy license cx lite cx pro cx os insights invoice stripe",
 body="""
<h2 id="trial">How the trial works</h2>
<p>Every install starts with a 15-day free trial with every feature switched on. No credit card is needed.</p>
<h2 id="plans">Choose a plan</h2>
<div class="tw"><table><tr><th>Plan and price</th><th>What it includes</th></tr>
<tr><td><b>CX Lite</b><br>$3,500 per company per year</td><td>NPS and CSAT surveys, follow-up on every low score, customer scores on accounts, contacts, deals and cases, standard dashboards, 3 active surveys</td></tr>
<tr><td><b>CX Pro</b><br>$8,500 per company per year</td><td>Everything in CX Lite, plus survey rules on any record, answers sent to the right person, answer tags, approvals, late follow-up alerts, team email changes, up to 4 review sites, 15 active surveys</td></tr>
<tr><td><b>CX OS Insights</b> (recommended)<br>$16,000 per company per year</td><td>Everything in CX Pro, plus Revenue CX, one-page account reviews, Iris the AI agent, AI digital workers, AI translation of comments, more than one brand kit, unlimited active surveys</td></tr></table></div>
<p>All plans include support and upgrades, and come in the same package: move up a plan any time with no reinstall and nothing lost. We switch your license from trial to paid within one business day.</p>
<p>Prefer an invoice and order form, or a nonprofit or multi-year price? Email <a href="mailto:support@saleshub.info">support@saleshub.info</a>.</p>
<p><a href="/install/#trial">Buy a plan by card</a></p>
"""),

dict(slug="upgrade-to-2-6", topic="admin", kind="howto", minutes=2, img=None,
 title="Upgrade to version 2.6",
 summary="Install over your current version. Surveys, answers and follow-ups stay as they are.",
 keywords="upgrade 2.6 new version update release install over existing what's new",
 body="""
<h2 id="how">How to upgrade</h2>
<ol class="steps">
<li>Turn on <b>Feed Tracking for Case</b> if it isn’t already (Setup &gt; Feed Tracking &gt; Case).</li>
<li>Install the latest version from the <a href="/install/#install">install links</a>, sandbox first.</li>
<li>Give yourself the <b>CX OS Admin</b> role if you do not have it (Setup &gt; Users &gt; your user &gt; Permission Set Group Assignments). Without it, Setup shows “Your CX OS role cannot see part of this”. <a href="/help/cx-os-role-missing/">How to fix it</a>.</li>
<li>Open the app and follow <b>Get started</b> to switch on anything new, and give your team their roles in <b>Your people</b>.</li>
</ol>
<p>The upgrade keeps your surveys, answers and follow-ups exactly as they are. Prefer we do it? We can install it for you on a date you choose.</p>
<p>See <a href="/whats-new/">what’s new in 2.6</a> and the <a href="/release-notes/">release notes</a>.</p>
"""),

dict(slug="contact-support", topic="admin", kind="howto", minutes=1, img=None,
 title="Before you contact support: what to send us",
 summary="Six details that let us fix it in one reply instead of three.",
 keywords="contact support help ticket escalate email phone what to include screenshot",
 body="""
<p>Send these and we can usually solve it in one reply:</p>
<ul class="checks">
<li>Your org: production or sandbox, and your package version.</li>
<li>The survey or automation name.</li>
<li>The affected user or record.</li>
<li>A screenshot, and the time it happened.</li>
<li>What you expected, and what happened instead.</li>
<li>What you’ve already checked.</li>
</ul>
<p>Email <a href="mailto:support@saleshub.info">support@saleshub.info</a> (answered within one business day) or call <a href="tel:+18337332468">1 (833) 733-2468</a>, US business hours.</p>
"""),
]

GUIDES = [
    ("Getting started guide", "Navigate the platform, build and send surveys, read analytics.", "/files/docs/NPS-Survey-CX-OS-Getting-Started-Guide.pdf", "start"),
    ("Dashboards, Responses and Close the Loop", "Version 2.6. Read the dashboard and close every loop on time.", "/files/docs/NPS-Survey-CX-OS-Dashboards-Responses-Close-the-Loop-Guide.pdf", "loop"),
    ("Configuration resource pack", "Install, access, automation, reporting, go-live and troubleshooting.", "/files/docs/NPS-Survey-CX-OS-Configuration-Resource-Pack.pdf", "admin"),
    ("Installation and configuration guide", "Every install step with screenshots.", "/files/docs/NPS-Survey-Installation-and-Configuration-Guide.pdf", "start"),
    ("Survey scheduler and reminders", "Send from event records and remind non-responders.", "/files/docs/NPS-Survey-CX-OS-Survey-Scheduler-and-Reminders.pdf", "automation"),
    ("Dashboards quick guide", "The NPS Dashboard on one page.", "/files/docs/NPS-Survey-CX-OS-Dashboards-Quick-Guide.pdf", "analytics"),
    ("Data sheet", "Security, architecture and plans for your review team.", "/files/docs/NPS-Survey-CX-OS-Data-Sheet.pdf", "admin"),
    ("7 surveys every Salesforce org should automate", "Best-practice playbook.", "/files/docs/7-Surveys-Every-Salesforce-Org-Should-Automate.pdf", "surveys"),
    ("Customer journey mapping", "Map feedback to every stage of the journey.", "/files/docs/NPS-Survey-Customer-Journey-Mapping.pdf", "surveys"),
]

VIDEOS = [
    ("The full demo", "2.5 minutes, start to finish.", "/watch/full-demo/", "/files/NPS-CXOS-Demo-Maya-poster.jpg"),
    ("Close the Loop in action", "From an unhappy answer to a saved customer.", "/files/NPS-CXOS-Loop-Demo-4K.mp4", "/files/NPS-CXOS-Loop-Demo-poster.jpg"),
    ("NPS Survey CX OS in 60 seconds", "The platform at a glance.", "/files/NPS-CXOS-60-Seconds-4K.mp4", "/files/NPS-CXOS-60-Seconds-poster.jpg"),
]

POPULAR = ["install-fails-feed-tracking", "survey-link-not-opening", "survey-emails-not-sending", "automation-not-sending", "dashboard-blank-or-missing", "give-your-team-access"]
