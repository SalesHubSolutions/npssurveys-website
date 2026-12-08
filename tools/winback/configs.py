# Win-back demo configs. Each company = palette + copy + demo data. Renders through template.html.
import json, copy
V = json.load(open('/home/claude/winback/vastian.json'))

def palette(p):
    d = {}
    d['ROOTCSS'] = (":root{--deep:%(deep)s;--klein:%(klein)s;--mid:%(mid)s;--light:%(light)s;--pale:%(pale)s;--mist:%(mist)s;"
                    "--ink:%(ink)s;--muted:%(muted)s;--det:#EB6665;--pas:#E7E7E7;--pro:#267A72;--needle:#687385;--cta:#F1DFC0;--line:%(line)s}") % p
    d['HEROBG'] = (".hero{background:linear-gradient(100deg,%(g1)s 0%%,%(g2)s 48%%,%(g3)s 100%%),url('%(img)s') center/cover no-repeat;"
                   "background-color:%(deep)s;color:#fff;padding:56px 0 88px}") % p
    d['HEROP'] = ".hero p{font-size:18px;max-width:700px;margin:0 0 28px;color:%(onhero)s}" % p
    d['VBBAR'] = ".vb .bar{background:%(klein)s;display:block;padding:14px 18px}" % p
    d['VBBTN'] = ".vb .btn-pri{background:%(klein)s}" % p
    d['VBLABEL'] = ".vb label{color:%(ink)s}" % p
    d['ROINOTE'] = ".roi-out .note{color:%(onhero)s}" % p
    d['VLOCKCSS'] = (".vlock{display:flex;align-items:center;gap:12px;margin:0 0 22px}.vlock span{font-size:26px;font-weight:600;"
                     "letter-spacing:-.01em;color:%(onhero)s}") % p
    d['JSROWS'] = V['JSROWS'].replace("'#A3527F'", "'%s'" % p['mid']).replace("'#6F0A4B'", "'%s'" % p['klein'])
    return d

def utm(slug, content):
    return ("https://calendly.com/npssurvey/demo?utm_source=%s_demo&amp;utm_medium=demo_page&amp;utm_campaign=%s_winback&amp;utm_content=%s"
            % (slug, slug, content))

def hero(slug, name, h1, p, facts, logo=''):
    lg = ('<img src="%s" alt="" height="40" onerror="this.style.display=\'none\'">' % logo) if logo else ''
    f = '\n'.join('    <div class="fact"><b>%s</b>%s</div>' % x for x in facts)
    return ('''  <a class="brand" href="https://www.npssurveys.com/?utm_source=%(s)s_demo&amp;utm_medium=demo_page&amp;utm_campaign=%(s)s_winback" aria-label="NPS Survey CX OS by SalesHub">
    <svg width="34" height="34" viewBox="0 0 100 100" aria-hidden="true"><path d="M31.07 77.03 A33 33 0 1 1 68.93 77.03" fill="none" stroke="#fff" stroke-width="14" stroke-linecap="round"/><circle cx="50" cy="83" r="7.5" fill="#fff"/></svg>
    <span><b>NPS Survey</b><small>CX OS by SalesHub</small></span>
  </a>
  <span class="tag">Prepared for %(n)s</span>
</div></header>

<section class="hero"><div class="wrap">
  <div class="vlock">%(lg)s<span>%(n)s</span></div>
  <h1>%(h1)s</h1>
  <p>%(p)s</p>
  <a class="btn btn-cta" href="%(u)s">Book a 30-minute walkthrough</a>
  <div class="facts">
%(f)s
  </div>''') % dict(s=slug, n=name, lg=lg, h1=h1, p=p, u=utm(slug, 'hero'), f=f)

def note(kicker, h2, paras, side):
    ps = '\n'.join('        <p>%s</p>' % x for x in paras)
    ss = '\n'.join('        <div class="ns"><b>%s</b><span>%s</span></div>' % x for x in side)
    return '''  <section class="card note-card">
    <div class="note-grid">
      <div>
        <p class="kicker">%s</p>
        <h2>%s</h2>
%s
      </div>
      <div class="note-side">
%s
      </div>
    </div>
  </section>''' % (kicker, h2, ps, ss)

def opts(xs):
    return '\n'.join('            <option>%s</option>' % x for x in xs)

def form(moments, accts, prodlabel, prods, contact, roles):
    m = '\n'.join('            <option value="%s">%s</option>' % x for x in moments)
    r = ''.join('<option>%s</option>' % x for x in roles)
    return '''        <form id="reqForm">
          <label for="moment">Moment</label>
          <select id="moment">
%s
          </select>
          <label for="acct">Client</label>
          <select id="acct">
%s
          </select>
          <label for="prod">%s</label>
          <select id="prod">
%s
          </select>
          <div class="grid2" style="gap:16px">
            <div><label for="rname">Contact</label><input id="rname" value="%s" autocomplete="off"></div>
            <div><label for="role">Role</label><select id="role">%s</select></div>
          </div>
          <button class="btn btn-pri" type="submit">Trigger the survey</button>
        </form>''' % (m, opts(accts), prodlabel, opts(prods), contact, r)

def p4top(lead, nps, resp, contacted, risk):
    return '''      <p class="lead">%s</p>
      <div class="kpis">
        <div class="kpi"><div class="v" id="kNps">%s</div><div class="l">Client NPS, all accounts</div></div>
        <div class="kpi"><div class="v" id="kResp">%s</div><div class="l">Responses this quarter</div></div>
        <div class="kpi"><div class="v">%s</div><div class="l">Detractors contacted within 2 days</div></div>
        <div class="kpi"><div class="v" id="kRisk">%s</div><div class="l">Accounts flagged at renewal risk</div></div>''' % (lead, nps, resp, contacted, risk)

def p4side(themes, insight, whyh, whyp, pulse):
    th = ''.join('<span class="theme"><b>%s</b> · %s</span>' % x for x in themes)
    pu = '\n'.join('              <div class="kpi"><div class="v">%s</div><div class="l">%s</div></div>' % x for x in pulse)
    return '''          <h3 style="margin:0 0 12px;font-size:16px">What clients mention most (AI themes)</h3>
          <div class="themes">
            %s
          </div>
          <p class="note" style="margin-top:16px">%s</p>
          <div class="why" style="margin-top:20px">
            <h3>%s</h3>
            <p style="margin:0 0 8px;font-size:14px">%s</p>
            <div class="pulse">
%s
            </div>
          </div>''' % (th, insight, whyh, whyp, pu)

def roi(kicker, h2, lead, acc, acv):
    r = V['ROI']
    r = r.replace('The ROI of quality, applied to customer experience', kicker)
    r = r.replace('What keeping a few more customers is worth', h2)
    r = r.replace("Michelle makes the business case for compliance. Here's the same case for closing the loop. Put in your own numbers; nothing leaves this page.", lead)
    r = r.replace('Customer accounts', 'Client accounts').replace('value="1200"', 'value="%d"' % acc).replace('value="12000"', 'value="%d"' % acv)
    return r

def offer(slug, h2, intro, first_program, why_h, why, part_h2, part_intro, part_items, part_close, photo, photo_alt):
    wl = '\n'.join('          <li>%s</li>' % x for x in why)
    pl = '\n'.join('          <li>%s</li>' % x for x in part_items)
    return '''  <section class="offer card">
    <div class="offer-grid">
      <div>
        <h2>%(h2)s</h2>
        <p>%(intro)s</p>
        <ul>
          <li><b>Before the call:</b> we check your Salesforce org's settings so the install goes through the first time.</li>
          <li><b>30-minute call:</b> we install it with you and send your first survey together.</li>
          <li><b>60 days free</b> on CX OS Insights, our top plan, starting with one program you choose: %(fp)s.</li>
          <li><b>Day 60:</b> a short readout with your client NPS, follow-up rate and the top fixes clients asked for.</li>
        </ul>
        <a class="btn btn-cta" href="%(u1)s">Book the install call</a>
      </div>
      <div class="why">
        <h3>%(wh)s</h3>
        <ul>
%(wl)s
        </ul>
      </div>
    </div>
  </section>

  <section class="offer card">
    <div class="offer-grid">
      <div>
        <h2>%(ph)s</h2>
        <p>%(pi)s</p>
        <ul>
%(pl)s
        </ul>
        <p>%(pc)s</p>
        <a class="btn btn-sec" href="%(u2)s">Talk about a partnership</a>
      </div>
      <div>
        <div class="photo"><img src="%(img)s" alt="%(alt)s" loading="lazy" onerror="this.parentNode.style.display='none'"></div>
        <div class="why">
        <h3>What the platform does today</h3>
        <ul>
          <li>131 survey templates and 67 question types: NPS, CSAT, effort and custom</li>
          <li>Close-the-loop follow-ups with owners, due dates and outcomes</li>
          <li>AI themes and root causes from every comment</li>
          <li>Promoters asked for a Google review; unhappy clients get a follow-up instead</li>
          <li>Live dashboards, Slack alerts and Brand Kit for one-click branding</li>
        </ul>
      </div>
      </div>
    </div>
  </section>''' % dict(h2=h2, intro=intro, fp=first_program, u1=utm(slug, 'offer'), wh=why_h, wl=wl, ph=part_h2, pi=part_intro,
                       pl=pl, pc=part_close, u2=utm(slug, 'partner'), img=photo, alt=photo_alt)

def footer(name):
    return ('    Working demo prepared by SalesHub, LLC for %s. Not affiliated with or endorsed by %s. Client names, people and scores in this demo are fictional. '
            'Questions: <a href="mailto:support@saleshub.info">support@saleshub.info</a> · 1 (833) 733-2468 · <a href="https://www.npssurveys.com">npssurveys.com</a>') % (name, name)

def jsdata(state, prods, segs, moms, M):
    js = lambda x: json.dumps(x).replace('"', "'")
    lines = ["  var state={moment:'support',acct:%s,prod:%s,name:%s,role:%s,rec:null,score:null};" % tuple(js(x) for x in state),
             "  var prods=%s;" % js(prods), "  var segs=%s;" % js(segs), "  var moms=%s;" % js(moms), "  var M={"]
    rows = []
    for k, (label, rec, q, owner, bar) in M.items():
        rows.append("    %s:{label:%s,rec:%s,q:function(){return %s},owner:%s,bar:%s}" % (k, js(label), js(rec), q, js(owner), js(bar)))
    return '\n'.join(lines + [',\n'.join(rows), '  };'])

def jsloop(low_lead, lowf2h_web, lowf2_web, lowf2h, lowf2, f3_web, f3, hi_web_lead, hi_lead, hi_f1h_web, hi_f1h, hi_f1_web, hi_f1, hi_f2h_web, hi_f2h, hi_f2_web, hi_f2):
    return V['JSLOOP'] \
        .replace("An unhappy answer doesn\\'t sit in a report. It becomes work, with an owner and a deadline, like any corrective action.", low_lead) \
        .replace("'Education team alerted in Slack'", lowf2h_web).replace("'Posted to #webinar-feedback with the comment.'", lowf2_web) \
        .replace("'Account flagged at renewal risk'", lowf2h).replace("'Renewal in 94 days. The account owner and CSM are alerted in Slack.'", lowf2) \
        .replace("'\"Thank them, ask which part missed the mark, offer the recording and slides.\"'", f3_web) \
        .replace("'\"Apologize for the delay, confirm the fix before the survey visit, offer a direct line until it\\'s done.\"'", f3) \
        .replace("'A delighted attendee is a warm lead. Sales hears about it the same day.'", hi_web_lead) \
        .replace("'A delighted customer is a reference waiting to be asked.'", hi_lead) \
        .replace("'Demo request created'", hi_f1h_web).replace("'Thank-you sent'", hi_f1h) \
        .replace("'A lead is created for sales with the comment and webinar topic.'", hi_f1_web) \
        .replace("'A short thank-you from the account team goes out automatically.'", hi_f1) \
        .replace("'Sales alerted in Slack'", hi_f2h_web).replace("'Review invitation'", hi_f2h) \
        .replace("'Posted to #new-leads so someone follows up within a day.'", hi_f2_web) \
        .replace("'Invited to share the experience in a G2 review or a customer story.'", hi_f2)

def jsupd(resp2, risk2):
    return V['JSUPD'].replace("'2,317'", "'%s'" % resp2).replace("'12'", "'%s'" % risk2)

def q(s):  # JS single-quoted string literal
    return "'" + s.replace("\\", "\\\\").replace("'", "\\'") + "'"
