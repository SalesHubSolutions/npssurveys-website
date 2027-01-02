"""Build the Insights blog: content/insights/*.html -> insights/<slug>/index.html + insights/index.html + sitemap.
Each content file starts with a JSON front-matter block between <!--META and META--> :
  {"slug","title","description","date":"YYYY-MM-DD","author","tags":[...],"read":"6 min","cta":"switch|roi|trial"}
Run: python3 tools/build_insights.py
"""
import json, re, glob, os, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = "https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=npssurveys.com&utm_medium=blog&utm_campaign=cxos_insights"
SITE = "https://www.npssurveys.com"
CAL = "https://calendly.com/npssurvey/demo?utm_source=npssurveys.com&utm_medium=blog&utm_campaign=cxos_insights"

CSS = """:root{--blue:#002FA7;--blue-deep:#002FA7;--yellow:#FFFFFF;--navy:#0F1A3D;--bg:#fff;--bg-tint:#F4F7FF;--surface:#fff;--line:#DCE4F7;--fg:#0F1A3D;--fg-soft:#3B4877;--fg-mute:#5E6B98;--link:#002FA7;--font:"IBM Plex Sans",system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
h1,h2,.h2{font-family:"IBM Plex Serif",Georgia,"Times New Roman",serif!important;font-weight:600!important;letter-spacing:-.012em!important}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0A1230;--bg-tint:#111C45;--surface:#111C45;--line:#24326A;--fg:#EEF2FF;--fg-soft:#C5D0F2;--fg-mute:#97A5D6;--link:#8FB0FF}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--fg);font-family:var(--font);font-size:17px;line-height:1.65}
a{color:var(--link)}img{max-width:100%}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}.narrow{max-width:760px;margin:0 auto;padding:0 20px}
.annc{background:#EDF1FB;color:#002FA7;font-weight:600;font-size:.9rem;text-align:center;padding:9px 16px}.annc a{color:#002FA7}
header{background:var(--blue-deep);color:#fff}header .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;padding-block:14px}
.logo{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800}.logo img{width:36px;height:36px}.logo small{display:block;font-weight:600;font-size:.72rem;opacity:.8}
nav a{color:#fff;text-decoration:none;font-weight:600;margin-left:18px;font-size:.95rem}nav a.btn{background:#fff;color:#002FA7;padding:9px 16px;border-radius:999px}
@media (max-width:720px){nav a:not(.btn){display:none}}
.hero{background:#002FA7;color:#fff;padding:52px 0 56px}
.hero h1{font-size:clamp(1.9rem,4.2vw,2.9rem);line-height:1.1;margin:10px 0 12px;font-weight:800}.hero p{color:#D6E2FF;font-size:1.1rem;margin:0}
.crumb{font-size:.88rem;color:#D6E2FF}.crumb a{color:#fff}.meta{margin-top:16px;font-size:.88rem;color:#D6E2FF}
article{padding:44px 0 20px}article h2{font-size:1.6rem;line-height:1.2;margin:40px 0 10px}article h3{font-size:1.2rem;margin:28px 0 8px}
article p,article li{color:var(--fg-soft)}article strong{color:var(--fg)}
article table{width:100%;border-collapse:collapse;margin:18px 0;font-size:.95rem}article th,article td{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}article th{background:var(--bg-tint)}
.tw{overflow-x:auto}
.cta{background:var(--bg-tint);border:1px solid var(--line);border-radius:18px;padding:24px;margin:36px 0}.cta h3{margin:0 0 6px}.cta .call{margin:16px 0 0;font-size:.95rem;border-top:1px solid var(--line);padding-top:14px}.cta .call a{font-weight:700}
.b{display:inline-flex;align-items:center;font-weight:700;border-radius:999px;padding:12px 20px;text-decoration:none;margin:10px 10px 0 0}.b.p{background:#002FA7;color:#fff}.b.d{background:#fff;color:#002FA7;border:2px solid #002FA7}
figure.fig{margin:28px 0;}figure.fig svg{width:100%;height:auto;display:block;border-radius:18px;box-shadow:0 10px 30px rgba(12,24,74,.08)}@media (max-width:640px){figure.fig{overflow-x:auto}figure.fig svg{min-width:620px}}figure.fig figcaption{font-size:.85rem;color:var(--fg-mute);margin-top:8px;text-align:center}
.src{font-size:.88rem;color:var(--fg-mute);border-top:1px solid var(--line);margin-top:36px;padding-top:16px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;padding:40px 0 60px}
.card{border:1px solid var(--line);border-radius:18px;padding:22px;text-decoration:none;color:var(--fg);background:var(--surface);display:flex;flex-direction:column;gap:8px}
.card h2{font-size:1.2rem;margin:0;line-height:1.3}.card p{color:var(--fg-soft);margin:0;font-size:.95rem}.tag{font-size:.75rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--link)}
.card .more{margin-top:auto;font-weight:700;color:var(--link);font-size:.9rem}
footer{border-top:1px solid var(--line);padding:28px 0;font-size:.85rem;color:var(--fg-mute)}
"""

# Lead photos: front matter "photo" (Pexels URL without query) and "photo_alt". Real photos of people are approved; never add an "illustrative" caption.
PHOTO_CSS = ".lead-ph{margin:-34px 0 0}.lead-ph img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:18px;box-shadow:0 18px 44px rgba(4,11,38,.18)}.card{overflow:hidden}.card .cimg{display:block;margin:-22px -22px 8px;width:calc(100% + 44px);max-width:none;aspect-ratio:16/9;object-fit:cover;transition:transform .5s cubic-bezier(.2,.7,.2,1)}.card:hover .cimg{transform:scale(1.04)}"
def photo(p, w):
    if not p.get("photo"): return None
    return p["photo"] if p["photo"].startswith("/") else f'{p["photo"]}?auto=compress&cs=tinysrgb&w={w}'
def lead_photo(p):
    if not p.get("photo"): return ""
    alt = html.escape(html.unescape(p.get("photo_alt", "")))
    return f'<figure class="lead-ph"><img src="{photo(p, 1400)}" alt="{alt}" width="1400" height="788" fetchpriority="high"></figure>'
def card_photo(p):
    return f'<img class="cimg" src="{photo(p, 700)}" alt="" loading="lazy">' if p.get("photo") else ""

def head(title, desc, url, extra="", img=None):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}"><link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#002FA7">
<meta property="og:type" content="article"><meta property="og:site_name" content="NPS Survey CX OS"><meta property="og:url" content="{url}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{(SITE + img if img and img.startswith('/') else img) or SITE + '/share.png'}"><meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400&family=IBM+Plex+Serif:wght@500;600&display=swap">
<style>{CSS}{PHOTO_CSS}</style><link rel="stylesheet" href="/brand/scale.css">{extra}<link rel="stylesheet" href="/assets/depth.css?v=1"><link rel="stylesheet" href="/assets/footer.css?v=1"><link rel="stylesheet" href="/assets/header.css?v=1"></head><body>
<div class="sh"><div class="fam" role="navigation" aria-label="NPS Survey products"><div class="wrap"><span class="lbl">NPS Survey products</span><a href="/" aria-current="true"><span class="dot" aria-hidden="true"></span>For Salesforce <span class="tag">· native on AgentExchange</span></a><a href="https://app.npssurveys.com/?utm_source=npssurveys.com&amp;utm_medium=website&amp;utm_campaign=family&amp;utm_content=family_bar">CX360 Standalone <span class="tag">· any CRM or none</span> ↗</a><a class="help" href="/#switch">GetFeedback Direct has shut down. Switch →</a></div></div>

<div class="nav" role="banner"><div class="wrap">
  <a class="logo" href="/"><img src="/brand/logo/nps-survey-cx-os-mark-white.svg" alt=""><span>NPS Survey<small>CX OS by SalesHub</small></span></a>
  <ul id="navlinks">
    <li class="dd"><button type="button" class="ddb" aria-expanded="false">Product</button><div class="ddm wide"><div><h6>Suites</h6><a href="/#survey-studio">Survey Studio</a><a href="/#service">Service</a><a href="/#journeys">Customer Journey</a><a href="/#revenue">Sales: Revenue CX</a><a href="/sales-teams/">For sales teams</a><a href="/#intelligence">CX Intelligence & AI workers</a><a href="/#brand-kit">Brand Kit & Marketing</a><a class="all" href="/#platform">Platform overview →</a></div><div><h6>Choose and compare</h6><a href="/tour/"><b>Product tour</b><span>Every feature and the problem it solves</span></a><a href="/#compare"><b>Compare</b><span>Native vs. bolt-on survey tools</span></a><a href="/#reviews"><b>Reviews</b><span>Rated 5 stars on AppExchange</span></a><a href="/#switch"><b>Switch from GetFeedback</b><span>Move before December 31, 2026</span></a><a href="/#choose"><b>Which edition is right for me?</b><span>Salesforce-native or standalone, compared</span></a><a href="https://app.npssurveys.com/?utm_source=npssurveys.com&amp;utm_medium=website&amp;utm_campaign=family&amp;utm_content=nav_dd"><b>CX360 Standalone ↗</b><span>Not on Salesforce? AI surveys, service desk and AI agent for any CRM</span></a></div></div></li>
    <li class="dd"><button type="button" class="ddb" aria-expanded="false">Solutions</button><div class="ddm wide"><div><h6>Experiences</h6><a href="/#customer-experience">Customer experience</a><a href="/#employee-experience">Employee experience</a><a href="/#brand-experience">Brand experience</a><a href="/#market-research">Market research</a></div><div><h6>Industries</h6><a href="/#ind-commercial">B2B, SaaS & Technology</a><a href="/#ind-financial">Financial Services & Insurance</a><a href="/#ind-healthcare">Healthcare & Health-tech</a><a href="/#ind-manufacturing">Manufacturing & Distribution</a><a href="/#ind-consulting">Consulting & Professional Services</a><a href="/#ind-nonprofit">Nonprofit</a><a href="/#ind-education">Education</a><a class="all" href="/#industries">All industry blueprints →</a></div><div><h6>Public sector</h6><a href="/#public-sector">Public sector overview</a><a href="/#ind-sled">State & Local Government</a><a href="/#ind-federal">Federal Civilian Agencies</a><a href="/defense/">Defense</a></div></div></li>
    <li class="dd"><button type="button" class="ddb" aria-expanded="false">Resources</button><div class="ddm wide"><div><h6>Help &amp; Learning</h6><a href="/help/"><b>Help Center</b><span>Search fixes, how-tos and answers</span></a><a href="/#learn"><b>Learning Center</b><span>Learning paths by role, glossary, NPS calculator</span></a><a href="/help/#guides"><b>Guides &amp; videos</b><span>Admin and user guides, 4K walkthroughs</span></a><a href="/release-notes/"><b>What&#8217;s new</b><span>Every release, newest first</span></a><a href="/help/#contact"><b>Contact support</b><span>support@saleshub.info · 1 (833) 733-2468</span></a></div><div><h6>Insights &amp; tools</h6><a href="/insights/"><b>Insights blog</b><span>Playbooks for real CX problems, every week</span></a><a href="/#roi"><b>ROI calculator</b><span>Build your business case in 60 seconds</span></a><a href="/cx-health/"><b>CX health check</b><span>Score your feedback loop in 2 minutes</span></a><a href="/close-the-loop/"><b>Free PDF: the CFO business case</b><span>Close the Loop, Issue 01</span></a><a href="/#resources"><b>Offering sheets &amp; blueprints</b><span>Industry and public-sector downloads</span></a></div></div></li>
    <li><a href="/#partners">Partners</a></li><li><a href="/#pricing">Pricing</a></li>
  </ul>
  <div class="acts"><a class="btn ghost" href="/#demo">Book a demo</a><a class="btn primary" href="https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=npssurveys.com&utm_medium=website&utm_campaign=cxos_site&utm_content=nav" target="_blank" rel="noopener">Free trial</a></div>
  <button class="menu-btn" id="shMenu" aria-expanded="false" aria-controls="shDrawer">Menu</button>
</div>
<div class="drawer" id="shDrawer" hidden><div class="wrap">
  <div><h6>Product</h6><a href="/#platform">Platform</a><a href="/sales-teams/">For sales teams</a><a href="/#compare">Compare</a><a href="/#reviews">Reviews</a><a href="/#switch">Switch from GetFeedback</a><a href="/#choose">Which edition is right?</a><a href="https://app.npssurveys.com/?utm_source=npssurveys.com&amp;utm_medium=website&amp;utm_campaign=family&amp;utm_content=drawer">CX360 Standalone ↗</a></div>
  <div><h6>Solutions</h6><a href="/#customer-experience">Customer experience</a><a href="/#employee-experience">Employee experience</a><a href="/#brand-experience">Brand experience</a><a href="/#market-research">Market research</a><a href="/#industries">All industries</a><a href="/#public-sector">Public sector</a><a href="/defense/">Defense</a><a href="/#ind-healthcare">Healthcare</a></div>
  <div><h6>Help &amp; Learning</h6><a href="/help/">Help Center</a><a href="/#learn">Learning Center</a><a href="/help/#guides">Guides &amp; videos</a><a href="/release-notes/">What&#8217;s new</a><a href="/help/#contact">Contact support</a></div>
  <div><h6>Insights &amp; tools</h6><a href="/insights/">Insights blog</a><a href="/#roi">ROI calculator</a><a href="/cx-health/">CX health check</a><a href="/close-the-loop/">CFO business case PDF</a><a href="/#resources">Offering sheets</a></div>
  <div><h6>Company</h6><a href="/#partners">Partners</a><a href="/#pricing">Pricing</a><a href="/#demo">Book a demo</a></div>
</div></div></div></div>"""

FOOT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "site_footer.html")).read() + """<script src="/assets/header.js?v=1" defer></script><script src="/assets/chat/chat.js" defer></script>
</body></html>"""

CTAS = {
 "switch": ("Moving off GetFeedback or Delighted?", "Keep your surveys, follow-up and dashboards inside Salesforce. Start the 15-day free trial, or book a 30-minute switch call.", [("Start the free trial", "p", "trial"), ("See the switch plan", "d", "/#switch")]),
 "roi": ("Build the business case in 60 seconds", "Put in your accounts, revenue and churn and get a one-page case you can send to finance.", [("Open the ROI calculator", "d", "/#roi"), ("Start the free trial", "p", "trial")]),
 "public": ("Measure service where it happens", "NPS Survey CX OS runs inside the Salesforce org your agency already uses. Buy through Carahsoft or start on AgentExchange.", [("Public sector solutions", "d", "/#public-sector"), ("Start the free trial", "p", "trial")]),
 "partner": ("Deliver the migration, keep the services", "Implementation partners keep 100% of their services revenue and earn 25% of the first-year subscription plus 10% of every renewal.", [("See the partner program", "p", "/#partners"), ("See the switch plan", "d", "/#switch")]),
 "trial": ("Close the loop on every score", "NPS, CSAT and CES surveys that send themselves, land on the record and give every unhappy customer an owner, 100% inside Salesforce.", [("Start the free trial", "p", "trial"), ("Book a demo", "d", "/#demo")]),
}

def cta_html(kind, slug):
    t, p, bs = CTAS[kind]
    links = "".join(f'<a class="b {c}" href="{(LIST+"&utm_content=blog_"+slug) if h=="trial" else h}"{" target=_blank rel=noopener" if h=="trial" else ""}>{l} &rarr;</a>' for l, c, h in bs)
    call = f'<p class="call">Prefer to talk it through? <a href="{CAL}&utm_content=blog_call_{slug}" target="_blank" rel="noopener">Book a 30-minute call</a> with our team. We will look at your org and your surveys with you.</p>'
    return f'<div class="cta"><h3>{t}</h3><p>{p}</p>{links}{call}</div>'

def load():
    posts = []
    for f in glob.glob(os.path.join(ROOT, "content/insights/*.html")):
        raw = open(f).read()
        m = re.match(r"\s*<!--META\s*(\{.*?\})\s*META-->(.*)", raw, re.S)
        meta = json.loads(m.group(1)); meta["body"] = m.group(2); posts.append(meta)
    return sorted(posts, key=lambda p: (p["date"], p["slug"]), reverse=True)

def figs(body):
    def rep(m):
        name, _, cap = m.group(1).partition("|")
        svg = open(os.path.join(ROOT, "content/figures", name.strip() + ".svg")).read()
        return f'<figure class="fig">{svg}<figcaption>{html.escape(cap.strip())}</figcaption></figure>'
    return re.sub(r"\{\{FIG:([^}]+)\}\}", rep, body)

def fmt(d): return datetime.date.fromisoformat(d).strftime("%B %-d, %Y")

def build():
    posts = load()
    for p in posts:
        url = f"{SITE}/insights/{p['slug']}/"
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "description": p["description"], "datePublished": p["date"],
              "author": {"@type": "Organization", "name": p.get("author", "SalesHub")}, "publisher": {"@type": "Organization", "name": "SalesHub, LLC"}, "mainEntityOfPage": url, "image": photo(p, 1200) or f"{SITE}/share.png"}
        body = figs(p["body"]).replace("{{CTA}}", cta_html(p.get("cta", "trial"), p["slug"])).replace("{{TRIAL}}", LIST + "&utm_content=blog_" + p["slug"])
        page = head(p["title"] + " | NPS Survey CX OS", p["description"], url, f'<link rel="stylesheet" href="/brand/scale-article.css"><script type="application/ld+json">{json.dumps(ld)}</script>', img=photo(p, 1200)) + f"""
<section class="hero"><div class="narrow"><div class="crumb"><a href="/insights/">Insights</a> &middot; {html.escape(" · ".join(p.get("tags", [])))}</div>
<h1>{html.escape(p["title"])}</h1><p>{html.escape(p["description"])}</p><div class="meta">{html.escape(p.get("author","SalesHub"))} &middot; {fmt(p["date"])} &middot; {p.get("read","")} read</div></div></section>
<main class="narrow">{lead_photo(p)}<article>{body}{cta_html(p.get("cta","trial"), p["slug"]) if "{{CTA}}" not in p["body"] else ""}</article></main>""" + FOOT.replace("</body>", '<script src="/assets/article.js?v=1" defer></script></body>')
        os.makedirs(os.path.join(ROOT, "insights", p["slug"]), exist_ok=True)
        page = page.replace('href="/assets/header.css?v=1"></head>', 'href="/assets/header.css?v=1"><link rel="stylesheet" href="/assets/article.css?v=1"></head>', 1)
        open(os.path.join(ROOT, "insights", p["slug"], "index.html"), "w").write(page)
    cards = "".join(f'<a class="card" href="/insights/{p["slug"]}/">{card_photo(p)}<span class="tag">{html.escape((p.get("tags") or [""])[0])}</span><h2>{html.escape(p["title"])}</h2><p>{html.escape(p["description"])}</p><span class="more">{fmt(p["date"])} &middot; {p.get("read","")} read &rarr;</span></a>' for p in posts)
    idx = head("Insights: customer experience inside Salesforce | NPS Survey CX OS", "Practical guides on NPS, CSAT and closed-loop feedback in Salesforce, for CX leaders, Salesforce admins and public sector teams.", f"{SITE}/insights/") + f"""
<section class="hero"><div class="wrap"><div class="crumb"><a href="/">Home</a> &middot; Insights</div><h1>Insights</h1><p>Practical guides on running feedback programs inside Salesforce, for CX leaders, admins and public sector teams. New posts every week.</p></div></section>
<main class="wrap"><div class="cards">{cards}</div></main>""" + FOOT
    open(os.path.join(ROOT, "insights", "index.html"), "w").write(idx)
    # sitemap
    sm = os.path.join(ROOT, "sitemap.xml"); s = open(sm).read()
    s = re.sub(r"\s*<url><loc>https://www\.npssurveys\.com/insights/[^<]*</loc>.*?</url>", "", s, flags=re.S)
    today = datetime.date.today().isoformat()
    add = f"\n  <url><loc>{SITE}/insights/</loc><lastmod>{today}</lastmod></url>" + "".join(f"\n  <url><loc>{SITE}/insights/{p['slug']}/</loc><lastmod>{p['date']}</lastmod></url>" for p in posts)
    s = s.replace("</urlset>", add + "\n</urlset>"); open(sm, "w").write(s)
    print("built", len(posts), "posts")

if __name__ == "__main__":
    build()
    import subprocess, sys as _s  # apply the site look to the pages just built
    subprocess.run([_s.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "new_look.py")], cwd=ROOT, check=True)
