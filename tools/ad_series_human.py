import sys; sys.path.insert(0,'/home/claude/ads'); from tpl import *
P='/home/claude/npssurveys-website/'; O=P+'brand/social-kit/'
AX='https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=social&utm_medium=qr&utm_campaign=cxos_series'
G=(38,122,114)
J=[
 ('nps-csat-ces','NPS, CSAT or CES?',['Three questions.','Three moments.'],'NPS for the relationship. CSAT when a case closes. CES right after a task. All inside Salesforce.','agent-headset.jpg','csat.webp',(.175,.08,.72,.75),.5,.3),
 ('win-loss','Why deals are really lost',['The rep said "Price."','The buyer said otherwise.'],'Ask the buyer one short question when an Opportunity closes. The answer sits next to the rep\'s reason.','manager-phone.jpg','opportunity.webp',(.0,.06,.62,.82),.5,.3),
 ('health','Renewal risk, before the call',['The last survey said 4.','Nobody told them.'],'A health signal on every Salesforce Account, so your team walks into renewals knowing.','review-tablet.jpg','account.webp',(.37,.13,.83,.80),.55,.3),
 ('how-it-works','How it works',['A case closes.','A customer answers. Iris acts.'],'Low score: an owner and a due date. Team alerted in Slack or Teams. Happy customer: a Google review ask.','agent-smile.jpg','case.webp',(.43,.10,.99,.80),.5,.3),
 ('partner','Built on the Salesforce Platform',['Feedback belongs next','to the customer record.'],'Every answer lands on the account, case or opportunity. Every follow-up is a Salesforce task.','team-huddle.jpg','dash.webp',(.175,.08,.80,.75),.5,.3),
 ('silent-churn','The quiet ones leave',['Most unhappy customers','never complain.'],'They just don\'t renew. Every low score gets an owner, a call, and a check that it worked.','team-meeting.jpg','act.webp',(.175,.08,.80,.80),.55,.4),
]
for n,k,h,b,ph,sc,cr,fx,fy in J:
    build_human(O+'series-'+n+'-1080x1350.jpg',k,h,b,P+'brand/photos/'+ph,P+'assets/product/'+sc,cr,'npssurveys.com',AX,'Scan for a free trial',pfx=fx,pfy=fy)
    print(n)
