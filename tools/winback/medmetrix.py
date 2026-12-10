# Current-customer upgrade demo for Med-Metrix. Unlike build.py (win-back pages), there is no trial,
# price, ROI or partnership section: the page shows what 2.6 adds and how the upgrade works.
# Run: copy tools/winback to /home/claude/winback, then python3 tools/winback/medmetrix.py
import re, sys
sys.path.insert(0, '/home/claude/winback')
from configs import *

SLUG, NAME = 'medmetrix', 'Med-Metrix'
CAMP = 'utm_source=medmetrix_demo&amp;utm_medium=demo_page&amp;utm_campaign=medmetrix_upgrade'
def link(path, label):
    return '<a href="https://www.npssurveys.com%s?%s">%s</a>' % (path, CAMP, label)

PAL = dict(deep='#0F1A3D', klein='#002FA7', mid='#4A6FD0', light='#BFD0F5', pale='#E8EEFA', mist='#F6F8FC', ink='#0F1A3D', muted='#5A6787',
           line='#D3DCF3', onhero='#DCE5FF', g1='rgba(0,47,167,.97)', g2='rgba(0,47,167,.90)', g3='rgba(0,47,167,.62)',
           img='https://images.pexels.com/photos/3184465/pexels-photo-3184465.jpeg?auto=compress&w=1920')

d = palette(PAL)
d['ROOTCSS'] = d['ROOTCSS'].replace('--cta:#F1DFC0', '--cta:#FFD60A')
d['TITLE'] = '<title>Med-Metrix: try NPS Survey CX OS 2.6 on your own client survey</title>'
d['HERO'] = hero(SLUG, NAME,
    'See what your next client survey could look like.',
    'This is a working demo built around Med-Metrix: your annual client survey, the reports Client Services needs, and a follow-up for every unhappy client. Click through it in about two minutes.',
    [('Your reports, built in', 'Surveys sent, response rate, promoters and detractors, with filters.'),
     ('Nothing is lost', 'Your surveys and responses stay exactly as they are.'),
     ('We do the upgrade', 'Sandbox first, then production after hours.')])
d['HERO'] = d['HERO'].replace('Book a 30-minute walkthrough</a>', 'Book a walkthrough</a>').replace('medmetrix_winback', 'medmetrix_upgrade')
d['HERO'] = re.sub(r'(<a class="btn btn-cta" href=")[^"]+(">)[^<]+', r'\1#try\2Try the demo', d['HERO'])
d['NOTE'] = note('For Ken and Client Services', 'Thank you. You helped shape this product.',
    ['<b>Ken,</b> in your AppExchange review you wrote that we \u201cimplemented many of our changes and suggestions.\u201d Those suggestions made NPS Survey better for every customer, and we have not forgotten it.',
     'Version 2.6 is our biggest release so far, and we would like Med-Metrix to have all of it, with us doing the work.',
     'The demo below follows one client answer from the survey to the report. Start with a low score, because that is where it helps most.'],
    [('1', 'place to see who was asked, who answered and how they scored'), ('6', 'ready-made roles, so each person sees the screens they need'), ('131', 'survey templates to start from')])
d['P1LEAD'] = '      <p class="lead">The annual client survey is the place to start. The same setup can also ask one short question after a support request, an implementation or a training session.</p>'
d['FORM'] = form([('qbr', 'Annual client survey'), ('support', 'Support request resolved'), ('golive', 'Implementation complete'), ('webinar', 'Training session attended')],
    ['Riverbend Regional Hospital', 'Summit Ridge Physicians', 'Harborlight Medical Group', 'Oakline Community Hospital'],
    'Med-Metrix service', ['Patient intake', 'Revenue integrity', 'Revenue collection', 'Business insights'],
    'Dana Brooks', ['VP, Revenue Cycle', 'Chief Financial Officer', 'Practice Administrator', 'Patient Access Director'])
d['P2LEAD'] = '      <p class="lead">One short question by email, with the Med-Metrix name on it. Your clients need no login. Reminders go only to people who have not answered.</p>'
d['EBAR'] = '          <div class="bar"><span class="vname">Med-Metrix</span><span class="vsub">A quick question about your experience</span></div>'
d['EQ'] = '            <p style="margin:0 0 4px"><b id="eQ">How likely are you to recommend Med-Metrix to a colleague?</b></p>'
cmts = {'qbr': 'Good people to work with. I would like the monthly summary a few days earlier, so I can share it with our CFO.',
        'support': 'My question was answered. A faster first reply would help.',
        'golive': 'The team was organized. We still need clearer training for our front desk staff.',
        'webinar': 'Useful session. I would like a short version for new hires.'}
d['ECMT'] = '            <textarea id="cmt">%s</textarea>' % cmts['qbr']
d['P4TOP'] = '''      <p class="lead">This is the report view for Client Services. The numbers here are for the demo, and your answer is already counted. Yours would come from your own surveys.</p>
      <div class="kpis">
        <div class="kpi"><div class="v" id="kSent">412</div><div class="l">Unique surveys sent</div></div>
        <div class="kpi"><div class="v" id="kRate">38%</div><div class="l">Clients who responded</div></div>
        <div class="kpi"><div class="v" id="kPro">62%</div><div class="l">Promoters</div></div>
        <div class="kpi"><div class="v" id="kDet">11%</div><div class="l">Detractors</div></div>
      </div>
      <div class="kpis" style="grid-template-columns:repeat(2,1fr)">
        <div class="kpi"><div class="v" id="kNps">+51</div><div class="l">Net Promoter Score</div></div>
        <div class="kpi"><div class="v" id="kOpen">17</div><div class="l">Low scores, each with an owner and a due date</div></div>'''
d['P4SIDE'] = '''          <h3 style="margin:0 0 12px;font-size:16px">What clients mention most (AI themes)</h3>
          <div class="themes">
            %s
          </div>
          <p class="note" style="margin-top:16px">Example insight: clients who ask for earlier reports tend to score lower. Changing that one thing would help the most accounts.</p>
          <div class="why" style="margin-top:20px">
            <h3>Filter it the way you work</h3>
            <p style="margin:0;font-size:14px">See the same numbers by survey, account, contact or month. Two more reports come with the upgrade: every answer by client, and every follow-up with what was said and done.</p>
          </div>''' % ''.join('<span class="theme"><b>%s</b> · %s</span>' % x for x in
    [('Report timing', '27%'), ('Responsiveness', '22%'), ('Denials follow-up', '18%'), ('Staff expertise', '16%'), ('Onboarding', '10%'), ('Training', '7%')])

caps = [('Know who answered', 'Surveys sent, response rate, promoters and detractors on one dashboard.'),
        ('Follow up on every low score', 'Each one opens a follow-up with an owner and a due date. One board shows open, in progress and closed.'),
        ('Give each person the right view', 'Six ready-made roles, from admin to executive, so you do not have to work out viewing rights yourself.'),
        ('Let reminders run themselves', 'Schedule the survey once. People who have not answered get a reminder.'),
        ('Read every comment faster', 'AI groups comments into themes and drafts a reply for your team to edit.'),
        ('Sound like Med-Metrix', 'Choose a tone, and every survey email follows it.')]
d['ROI'] = '''  <section class="card caps-card">
    <p class="kicker">What version 2.6 adds</p>
    <h2>What your team could use first</h2>
    <div class="caps">
%s
    </div>
  </section>''' % '\n'.join('      <div class="cap"><h3>%s</h3><p>%s</p></div>' % x for x in caps)
d['OFFER'] = '''  <section class="offer card">
    <div class="offer-grid">
      <div>
        <h2>How the upgrade would work</h2>
        <p>We do the work and keep a written record of every step for you.</p>
        <ol>
          <li><b>You pick a time</b> and give us temporary login access in Salesforce.</li>
          <li><b>Sandbox first.</b> We install it there and check your surveys and reports with you.</li>
          <li><b>Production next,</b> after business hours, only when you say it looks right.</li>
          <li><b>A short walkthrough</b> for you and Client Services on the new reports.</li>
        </ol>
        <p>Your surveys and responses stay as they are.</p>
        <a class="btn btn-cta" href="%s">Book a walkthrough</a>
      </div>
      <div class="why">
        <h3>Guides you can keep</h3>
        <ul>
          <li>%s</li>
          <li>%s</li>
          <li>%s</li>
          <li>%s</li>
          <li>%s</li>
        </ul>
        <p style="margin:0;font-size:14px">Questions? Write to <a href="mailto:support@saleshub.info">support@saleshub.info</a> or call 1 (833) 733-2468.</p>
      </div>
    </div>
  </section>''' % (utm(SLUG, 'upgrade').replace('medmetrix_winback', 'medmetrix_upgrade'),
    link('/files/docs/NPS-Survey-CX-OS-Dashboards-Responses-Close-the-Loop-Guide.pdf', 'Dashboards, responses and Close the Loop (PDF)'),
    link('/files/docs/NPS-Survey-CX-OS-Survey-Scheduler-and-Reminders.pdf', 'Survey scheduler and reminders (PDF)'),
    link('/files/docs/NPS-Survey-CX-OS-Getting-Started-Guide.pdf', 'Getting started guide (PDF)'),
    link('/whats-new/', 'What is new in 2.6') + '</li>\n          <li>' + link('/release-notes/', 'Release notes'),
    link('/help/', 'Help Center'))
d['OFFER'] = '''  <section class="card caps-card">
    <p class="kicker">Our thank-you to Med-Metrix</p>
    <h2>What we will do for you, at no extra charge</h2>
    <div class="caps">
%s
    </div>
  </section>

''' % '\n'.join('      <div class="cap"><h3>%s</h3><p>%s</p></div>' % x for x in [
    ('Upgrade you', 'We install the new version and test it. Nothing for your team to install.'),
    ('Deliver your report', 'We set up the response, promoter and detractor report and check it on your own survey data.'),
    ('Build your next annual survey', 'We set it up with Client Services and test it before any client sees it.'),
    ('Set up dashboards and access', 'Each person on your team gets the right view and the right permissions.'),
    ('Summarize the results', 'After the survey closes, you get a one-page summary to share with leadership.'),
    ('Stay in touch', 'A short check-in every quarter, so small problems get fixed early.')]) + d['OFFER']
d['FOOTER'] = footer(NAME)
J = jsdata(('Riverbend Regional Hospital', 'Patient intake', 'Dana Brooks', 'VP, Revenue Cycle'),
    [['Patient intake', 55], ['Revenue integrity', 49], ['Revenue collection', 46], ['Business insights', 58]],
    [['Hospitals', 47], ['Physician groups', 56]],
    [['Annual survey', 51], ['Support request', 44], ['Implementation', 53], ['Training', 61]],
    {'support': ('Support request resolved', 'Support case', q('How easy did Med-Metrix make it to resolve your request? Would you recommend our support to a colleague?'), 'Support team lead', 'Support request'),
     'golive': ('Implementation complete', 'Implementation project', q('How likely are you to recommend Med-Metrix to a colleague, based on this project?'), 'Implementation manager', 'Implementation'),
     'qbr': ('Annual client survey', 'Annual survey', q('How likely are you to recommend Med-Metrix to a colleague?'), 'Client Services lead', 'Annual survey'),
     'webinar': ('Training session attended', 'Training attendance', q('How likely are you to recommend this Med-Metrix training to a colleague?'), 'Training team', 'Training')})
d['JSDATA'] = J.replace("moment:'support'", "moment:'qbr'")
d['JSCMTS'] = '  var cmts=%s;' % json.dumps(cmts).replace('"', "'")
d['JSLOOP'] = jsloop("An unhappy answer doesn\\'t sit in a report. It becomes work, with an owner and a deadline.",
    q('Training team alerted in Slack'), q('Posted to the training channel with the comment.'),
    q('Account owner alerted'), q('The account owner sees the score and the comment the same day.'),
    q('"Thank them, ask which part missed the mark, offer the short version for new hires."'),
    q('"Thank them, repeat the request in their words, agree a date, then call back to confirm it is done."'),
    q('A happy attendee is worth a thank-you. The trainer hears about it the same day.'), q('A happy client is worth a thank-you, and the account team should know why.'),
    q('Thank-you sent'), q('Thank-you sent'), q('A short thank-you from the training team goes out automatically.'),
    q('A short thank-you from the account team goes out automatically.'),
    q('Shared with the trainer'), q('Shared with the account team'), q('The comment is posted in Slack so the trainer sees it.'),
    q('The comment is posted in Slack so the team sees what is working.'))
d['JSUPD'] = '''  // 412 sent; 156 answered: 96 promoters, 43 passives, 17 detractors
  var tally={sent:412,p:96,n:43,d:17};
  function kpis(){var t=tally,r=t.p+t.n+t.d,pc=function(x,y){return Math.round(x/y*100)};
    set('kSent',t.sent);set('kRate',pc(r,t.sent)+'%');set('kPro',pc(t.p,r)+'%');set('kDet',pc(t.d,r)+'%');set('kNps','+'+Math.round((t.p-t.d)/r*100));set('kOpen',t.d);}
  function updateDash(s){var dl=(s>=9?2:(s<=6?-1:0));var p=prods.filter(function(x){return x[0]===state.prod})[0];if(p){p[1]+=dl;}var mm=moms.filter(function(x){return x[0]===M[state.moment].bar})[0];if(mm){mm[1]+=dl;}
    tally.sent++;if(s>=9){tally.p++}else if(s<=6){tally.d++}else{tally.n++}kpis();bars();}
  kpis();'''

t = open('/home/claude/winback/template.html').read()
# FORM already carries its own <form> tag and button: drop the template's duplicate wrapper.
t = re.sub(r'        <form id="reqForm">\n\{\{FORM\}\}\n.*?</form>', '{{FORM}}', t, flags=re.S)
# No ROI calculator on this page.
t = re.sub(r"  function roi\(\).*?\n  bars\(\);", "  bars();", t, flags=re.S)
t = t.replace('<div class="card">\n    <div class="steps"', '<div class="card" id="try">\n    <div class="steps"')
for a, b in [('#E8D9C4', '#D3DCF3'), ('#FBF5EC', '#F6F8FC'), ('NPS by product', 'NPS by service'), ('By segment', 'By client type'),
             ('<span>Product</span>', '<span>Service</span>'), ('<span>Customer</span>', '<span>Client</span>'),
             ('The customer answers', 'Your client answers'), ("linked to the customer, product and moment", "linked to the client, service and moment"),
             ("That's the customer you can still save before renewal.", "That's the client you still have time to help."),
             ('Submit the form to see the record Salesforce creates.', 'Choose a client and press the button to see what Salesforce does.'),
             ('Assigned to the customer success manager', 'Assigned to the Client Services lead'),
             ('The customer heard back within 2 days.', 'The client heard back within 2 days.'),
             ('monthly product and service review', 'monthly service review'),
             ('rgba(74,6,50,', 'rgba(15,26,61,')]:
    t = t.replace(a, b)
t = t.replace('{{ROINOTE}}\n', '')
t = t.replace('.pulse{display:grid', '.caps-card{margin-top:40px;padding:32px}.caps-card h2{font-family:\'IBM Plex Serif\',Georgia,serif;font-weight:500;font-size:28px;margin:0 0 18px}'
    '.caps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.cap{background:var(--pale);border-radius:14px;padding:18px 20px}.cap h3{margin:0 0 6px;font-size:16px;color:var(--klein)}.cap p{margin:0;font-size:15px}'
    '.offer ol{padding-left:20px;margin:0 0 16px}@media (max-width:860px){.caps{grid-template-columns:1fr}}\n.pulse{display:grid', 1)
for k in ('JSLOOP',):
    for a, b in [('monthly product and service review', 'monthly service review'), ('Tagged so product leadership sees what keeps customers from a 9 or 10.', 'Tagged so leadership sees what keeps clients from a 9 or 10.'),
                 ('Team time goes to the customers who need it most.', 'Team time goes to the clients who need it most.'), ('Raises the product and segment score in real time.', 'Updates the service score right away.')]:
        d[k] = d[k].replace(a, b)
for k, v in d.items():
    t = t.replace('{{' + k + '}}', v)
assert not re.findall(r'\{\{[A-Z0-9]+\}\}', t), re.findall(r'\{\{[A-Z0-9]+\}\}', t)
out = sys.argv[1] if len(sys.argv) > 1 else 'demo/med-metrix/index.html'
open(out, 'w').write(t)
print('built', out, len(t))
