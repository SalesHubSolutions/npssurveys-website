import json, sys
sys.path.insert(0, '/home/claude/winback')
from configs import *

def esc_inner(s):  # text placed inside an existing JS single-quoted string
    return s.replace("\\", "\\\\").replace("'", "\\'")

def build(c):
    d = {}
    d.update(palette(c['pal']))
    d['TITLE'] = '<title>Client Experience for %s: NPS Survey CX OS working demo</title>' % c['name']
    d['HERO'] = hero(c['slug'], c['name'], c['h1'], c['hp'], c['facts'], c.get('logo', ''))
    d['NOTE'] = note(*c['note'])
    d['P1LEAD'] = '      <p class="lead">%s</p>' % c['p1lead']
    d['FORM'] = form(*c['form'])
    d['P2LEAD'] = '      <p class="lead">%s</p>' % c['p2lead']
    d['EBAR'] = '          <div class="bar"><span class="vname">%s</span><span class="vsub">A quick question about your experience</span></div>' % c['name']
    d['EQ'] = '            <p style="margin:0 0 4px"><b id="eQ">%s</b></p>' % c['eq']
    d['ECMT'] = '            <textarea id="cmt">%s</textarea>' % c['cmts']['support']
    d['P4TOP'] = p4top(*c['p4top'])
    d['P4SIDE'] = p4side(*c['p4side'])
    d['ROI'] = roi(*c['roi'])
    d['OFFER'] = offer(c['slug'], *c['offer'])
    d['FOOTER'] = footer(c['name'])
    d['JSDATA'] = jsdata(*c['jsdata'])
    d['JSCMTS'] = '  var cmts=%s;' % json.dumps(c['cmts']).replace('"', "'").replace("\\u2019", "'")
    d['JSLOOP'] = jsloop(*c['jsloop'])
    d['JSUPD'] = jsupd(*c['jsupd'])
    return d

# ---------------- InfoTrust ----------------
IT = dict(
 slug='infotrust', name='InfoTrust',
 pal=dict(deep='#17305A', klein='#2B5797', mid='#5B7FBF', light='#C9D6EE', pale='#EAF0FA', mist='#F6F8FC', ink='#0F1B33', muted='#5A6680',
          line='#DCE3F0', onhero='#E8EEF9', g1='rgba(23,48,90,.97)', g2='rgba(43,87,151,.92)', g3='rgba(43,87,151,.55)',
          img='https://images.pexels.com/photos/3184465/pexels-photo-3184465.jpeg?auto=compress&w=1920'),
 h1='InfoTrust makes marketing data trustworthy. This shows how to make every client relationship just as measurable.',
 hp='InfoTrust already publishes an NPS of 75. NPS Survey CX OS asks every client how it is going at the moments that matter, turns every unhappy answer into a follow-up with an owner, and shows leadership the result live, all inside your Salesforce.',
 facts=[('Our very first customer', 'InfoTrust started running NPS Survey in January 2020. We have been building ever since.'),
        ('Native to Salesforce', 'Security reviewed on AgentExchange. Client data never leaves your org.'),
        ('Governed, like your data', 'Every score is tied to the account, engagement and moment, with no exports to reconcile.')],
 note=('A note for Alex',
       'You built a 94% retention business on trusted data. Let\'s put the same rigor behind every client\'s voice.',
       ['<b>Alex,</b> InfoTrust was the very first company to run NPS Survey, back in January 2020. A first customer is something a small team never forgets, so this page is our thank-you and an invitation to see how far it has come.',
        'NPS Survey is now NPS Survey CX OS, a complete client experience platform inside Salesforce: 131 templates, 67 question types, AI that reads every comment, and a follow-up with an owner for every unhappy answer.',
        'Everything below is built around InfoTrust: your services, your clients\' key moments and the industries you serve. Take two minutes and click through it.'],
       [('75', 'the NPS InfoTrust publishes today'), ('94%', 'client retention to protect'), ('2020', 'the year InfoTrust became our first customer')]),
 p1lead='Feedback is asked for at the moments that decide a renewal: an implementation going live, a support ticket resolved, a quarterly business review, or a training session. Pick one to start.',
 form=([('support', 'Support ticket resolved'), ('golive', 'Implementation complete'), ('qbr', 'Quarterly business review'), ('webinar', 'Training session attended')],
       ['Northwind Retail Group', 'Harborview Brands', 'Meridian Media Co.', 'Crestline Insurance'],
       'InfoTrust service', ['Insights', 'Implement', 'Consent Governance', 'Tag Inspector', 'Google Marketing Platform'],
       'Dana Brooks', ['Director of Digital Analytics', 'VP of Marketing', 'Marketing Operations Manager', 'Data Privacy Lead']),
 p2lead='One short question by email, sent automatically with InfoTrust\'s name and branding. Brand Kit reads your website and applies your brand to every survey and email in one click. No login and no long form for your clients.',
 eq='How likely are you to recommend InfoTrust to a colleague?',
 cmts={'support': 'The team knows GA4 inside out, but our ticket on the consent banner took a week and our campaign launch is next Monday.',
       'golive': 'The implementation went live on time. Our marketers still are not sure which dashboards to trust for weekly reporting.',
       'qbr': 'Insights saves us hours every month. I would like clearer reporting for our CMO.',
       'webinar': 'Practical and useful. I would like to see how this works in our own setup.'},
 p4top=('One client experience score across every account, by service, industry and moment. Your response is already counted.', '+58', '1,184', '95%', '6'),
 p4side=([('Speed of support', '24%'), ('Data accuracy', '22%'), ('Consultant expertise', '19%'), ('Reporting clarity', '15%'), ('Consent and privacy', '11%'), ('Onboarding', '9%')],
         'Example insight: clients with a campaign launch in the next 30 days score lower when a support ticket runs past 2 days. Prioritizing those tickets protects both the launch and the renewal.',
         'Your own team, heard the same way',
         'The same loop works for your consultants. A short pulse asks how projects and workload are going, then tracks every idea to an answer.',
         [('+46', 'Employee NPS'), ('89%', '"I can raise a concern"'), ('81%', 'Ideas answered within 2 weeks')]),
 roi=('The ROI of trusted data, applied to client experience', 'What keeping a few more clients is worth',
      'You make the business case for trusted data every day. Here is the same case for closing the loop. Put in your own numbers; nothing leaves this page.', 300, 120000),
 offer=('Welcome back, InfoTrust',
        'You were there at the start. Here is what we would do to get you running on the new platform, with no effort from your team.',
        'support tickets, implementations, quarterly reviews or training',
        'Why this fits InfoTrust',
        ['Built around closing the loop, the same rigor you bring to data governance.',
         'Runs inside the Salesforce you already use. No new system to secure or review.',
         'Listed and security reviewed on <a href="https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3">Salesforce AgentExchange</a>.',
         'NPS, CSAT and effort scores by account, service and moment, with no reports to build.',
         'Promoters can be invited to give a review or a case study automatically.'],
        'Bigger than a survey: build it together',
        'Your clients are some of the best-known brands in the world, and many run Salesforce. Trusted client feedback is a natural next service, and it does not have to be built from scratch:',
        ['<b>Client experience as an InfoTrust service:</b> measure and improve your clients\' own customer experience, delivered by your consultants on our platform.',
         '<b>Feedback that joins the data:</b> survey scores tied to the same accounts and journeys your analytics already track.',
         '<b>Privacy first:</b> responses stay inside each client\'s Salesforce org, which fits the consent-first way you work.',
         '<b>Co-selling</b> to your clients who run Salesforce, with SalesHub delivering the platform underneath.'],
        'Ways to work together: referral, co-delivery or white-label. Let\'s find the one that fits your roadmap.',
        'https://images.pexels.com/photos/3184292/pexels-photo-3184292.jpeg?auto=compress&w=1200', 'Analytics team reviewing a dashboard together'),
 jsdata=(('Northwind Retail Group', 'Insights', 'Dana Brooks', 'Director of Digital Analytics'),
         [['Insights', 61], ['Implement', 54], ['Consent Governance', 49], ['Tag Inspector', 57], ['Google Marketing Platform', 46]],
         [['Retail and eCommerce', 59], ['CPG and multi-brand', 55], ['Media and publishing', 48], ['Finance and insurance', 52]],
         [['Quarterly review', 62], ['Implementation', 51], ['Support ticket', 44], ['Training', 66]],
         {'support': ('Support ticket resolved', 'Support ticket', q('How easy did InfoTrust make it to resolve your issue? Would you recommend our support to a colleague?'), 'Client success lead', 'Support ticket'),
          'golive': ('Implementation complete', 'Implementation project', "'How likely are you to recommend InfoTrust '+state.prod+' to a colleague, based on this project?'", 'Engagement manager', 'Implementation'),
          'qbr': ('Quarterly business review', 'Account review', q('How likely are you to recommend InfoTrust to a colleague at another brand?'), 'Client success lead', 'Quarterly review'),
          'webinar': ('Training session attended', 'Training attendance', q('How likely are you to recommend this InfoTrust training to a colleague?'), 'Education and marketing team', 'Training')}),
 jsloop=(esc_inner("An unhappy answer doesn't sit in a report. It becomes work, with an owner and a deadline."),
         q('Education team alerted in Slack'), q('Posted to #training-feedback with the comment.'),
         q('Account flagged at renewal risk'), q('Renewal in 94 days. The account owner and engagement manager are alerted in Slack.'),
         q('"Thank them, ask which part missed the mark, offer the recording and a follow-up session."'),
         q('"Apologize for the delay, confirm the fix before the campaign launch, offer a direct line until it is done."'),
         q('A delighted attendee is a warm lead. Sales hears about it the same day.'), q('A delighted client is a case study waiting to be asked.'),
         q('Demo request created'), q('Thank-you sent'), q('A lead is created for sales with the comment and training topic.'),
         q('A short thank-you from the engagement team goes out automatically.'),
         q('Sales alerted in Slack'), q('Review invitation'), q('Posted to #new-leads so someone follows up within a day.'),
         q('Invited to share the experience in a Google review or a case study.')),
 jsupd=('1,185', '7'),
)

# ---------------- OneLocal ----------------
OL = dict(
 slug='onelocal', name='OneLocal',
 pal=dict(deep='#0B3B3C', klein='#0F6466', mid='#3E9A9C', light='#BFE0E0', pale='#E6F4F4', mist='#F5FAFA', ink='#0B2223', muted='#546B6C',
          line='#D7E8E8', onhero='#E3F3F3', g1='rgba(11,59,60,.97)', g2='rgba(15,100,102,.92)', g3='rgba(15,100,102,.55)',
          img='https://images.pexels.com/photos/3184418/pexels-photo-3184418.jpeg?auto=compress&w=1920'),
 h1='OneLocal helps local businesses win more 5-star reviews. This shows how to win more 5-star renewals from those businesses, too.',
 hp='More than 3,500 local businesses trust OneLocal. NPS Survey CX OS asks every business how it is going at the moments that matter, turns every unhappy answer into a follow-up with an owner, and shows leadership the result live, all inside your Salesforce.',
 facts=[('A loop that saves the account', 'Every low score gets an owner, a due date and a recorded outcome before the business cancels.'),
        ('Native to Salesforce', 'Security reviewed on AgentExchange. Client data never leaves your org.'),
        ('Reviews, the way you sell them', 'Happy businesses are asked for a Google review. Unhappy ones get a call instead.')],
 note=('A note for Precious',
       'You help local businesses hear from their customers. Let\'s help OneLocal hear from every business, too.',
       ['<b>Precious,</b> OneLocal ran NPS Survey with us starting in 2024, and you were a great customer to work with. This page is our thank-you and an invitation to see how far it has come.',
        'NPS Survey is now NPS Survey CX OS, a complete client experience platform inside Salesforce: 131 templates, 67 question types, AI that reads every comment, and a follow-up with an owner for every unhappy answer.',
        'Everything below is built around OneLocal: your products, your merchants\' key moments and the industries you serve. Take two minutes and click through it.'],
       [('3,500+', 'local businesses trusting OneLocal'), ('4', 'moments where a renewal is won or lost'), ('2 days', 'to reach every unhappy business')]),
 p1lead='Feedback is asked for at the moments that decide a renewal: onboarding complete, a 90-day check-in, a support request resolved, or a training session. Pick one to start.',
 form=([('support', 'Support request resolved'), ('golive', 'Onboarding complete'), ('qbr', '90-day check-in'), ('webinar', 'Training session attended')],
       ['Maple Ridge Plumbing', 'Bayview Physiotherapy', 'Lakeside Collision', 'Glow Beauty Studio'],
       'OneLocal product', ['LocalReviews', 'LocalSites', 'LocalAds', 'LocalPresence', 'LocalResponse'],
       'Dana Brooks', ['Owner', 'Office Manager', 'Clinic Director', 'General Manager']),
 p2lead='One short question by email, sent automatically with OneLocal\'s name and branding. Brand Kit reads your website and applies your brand to every survey and email in one click. No login and no long form for your merchants.',
 eq='How likely are you to recommend OneLocal to another business owner?',
 cmts={'support': 'The review requests work great, but my website change took a week and I have a busy season starting.',
       'golive': 'Setup was quick. I am still not sure how to read my monthly report.',
       'qbr': 'We are getting more reviews and calls. I would like to see which ads bring the jobs.',
       'webinar': 'Helpful session. I would like a quick walkthrough for my front desk team.'},
 p4top=('One merchant experience score across every business, by product, industry and moment. Your response is already counted.', '+44', '3,962', '91%', '38'),
 p4side=([('More reviews', '26%'), ('Support response time', '21%'), ('Calls and bookings', '18%'), ('Monthly reporting', '14%'), ('Website changes', '12%'), ('Value for money', '9%')],
         'Example insight: businesses heading into their busy season score lower when a support request runs past 2 days. Prioritizing those requests protects the season and the renewal.',
         'Your own team, heard the same way',
         'The same loop works for your account managers. A short pulse asks how their book of business is going, then tracks every idea to an answer.',
         [('+38', 'Employee NPS'), ('87%', '"I can raise a concern"'), ('79%', 'Ideas answered within 2 weeks')]),
 roi=('The ROI of keeping local businesses', 'What keeping a few more businesses is worth',
      'Every saved cancellation is a full year of revenue. Put in your own numbers; nothing leaves this page.', 3500, 4740),
 offer=('Welcome back, OneLocal',
        'You were a great customer. Here is what we would do to get you running on the new platform, with no effort from your team.',
        'onboarding, 90-day check-ins, support requests or training',
        'Why this fits OneLocal',
        ['Built around closing the loop before a business cancels.',
         'Runs inside the Salesforce you already use. No new system to secure or review.',
         'Listed and security reviewed on <a href="https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3">Salesforce AgentExchange</a>.',
         'NPS, CSAT and effort scores by business, product and moment, with no reports to build.',
         'Happy businesses can be invited to give a testimonial or case study automatically.'],
        'Bigger than a survey: build it together',
        'You already sell reviews and messaging to thousands of local businesses. Client feedback that closes the loop is a natural next piece, and it does not have to be built from scratch:',
        ['<b>Feedback for every merchant:</b> a short survey after each job, with unhappy customers routed to the owner before they post a review.',
         '<b>Retention signals for your team:</b> merchant scores tied to the same accounts your account managers already work in Salesforce.',
         '<b>One platform underneath:</b> surveys, scoring, AI themes and follow-ups, delivered under the OneLocal name.',
         '<b>Co-selling</b> to agencies and franchise brands who run Salesforce.'],
        'Ways to work together: referral, embedded or white-label. Let\'s find the one that fits your roadmap.',
        'https://images.pexels.com/photos/3727512/pexels-photo-3727512.jpeg?auto=compress&w=1200', 'Local business owner smiling behind a shop counter'),
 jsdata=(('Maple Ridge Plumbing', 'LocalReviews', 'Dana Brooks', 'Owner'),
         [['LocalReviews', 56], ['LocalSites', 41], ['LocalAds', 37], ['LocalPresence', 48], ['LocalResponse', 45]],
         [['Home services', 47], ['Health and wellness', 52], ['Beauty and personal care', 44], ['Automotive', 39]],
         [['90-day check-in', 46], ['Onboarding', 53], ['Support request', 33], ['Training', 58]],
         {'support': ('Support request resolved', 'Support case', q('How easy did OneLocal make it to resolve your request? Would you recommend our support to another business owner?'), 'Support team lead', 'Support request'),
          'golive': ('Onboarding complete', 'Onboarding project', "'How likely are you to recommend OneLocal '+state.prod+' to another business owner, based on your setup?'", 'Account manager', 'Onboarding'),
          'qbr': ('90-day check-in', 'Account review', q('How likely are you to recommend OneLocal to another business owner?'), 'Account manager', '90-day check-in'),
          'webinar': ('Training session attended', 'Training attendance', q('How likely are you to recommend this OneLocal training to another business owner?'), 'Education and marketing team', 'Training')}),
 jsloop=(esc_inner("An unhappy answer doesn't sit in a report. It becomes work, with an owner and a deadline, before the business cancels."),
         q('Education team alerted in Slack'), q('Posted to #training-feedback with the comment.'),
         q('Account flagged at cancellation risk'), q('Renewal in 41 days. The account manager is alerted in Slack.'),
         q('"Thank them, ask which part missed the mark, offer a short one-on-one walkthrough."'),
         q('"Apologize for the delay, confirm the website change today, offer a direct line through the busy season."'),
         q('A delighted attendee is an upsell waiting to happen. Sales hears about it the same day.'), q('A delighted business is a testimonial waiting to be asked.'),
         q('Upsell opportunity created'), q('Thank-you sent'), q('An opportunity is created for the account manager with the comment.'),
         q('A short thank-you from the account manager goes out automatically.'),
         q('Account manager alerted in Slack'), q('Review invitation'), q('Posted to #upsell so someone follows up within a day.'),
         q('Invited to share the experience in a Google review or a testimonial.')),
 jsupd=('3,963', '39'),
)

if __name__ == '__main__':
    import subprocess
    for c in (IT, OL):
        json.dump(build(c), open('/home/claude/winback/%s.json' % c['slug'], 'w'), indent=1)
        subprocess.check_call(['python3', '/home/claude/winback/render.py', '/home/claude/winback/%s.json' % c['slug'], '/home/claude/winback/%s.html' % c['slug']])
        print('built', c['slug'])
