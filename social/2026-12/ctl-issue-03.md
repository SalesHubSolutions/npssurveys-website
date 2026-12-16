# GetFeedback Direct retires in 9 days. Here is how to keep your surveys in Salesforce

*Close the Loop, issue 03 · Tuesday, December 22, 2026 · by SalesHub*

[Cover: files/newsletter/covers/issue-03-getfeedback.png]

If your team runs NPS or CSAT surveys with GetFeedback Direct, you have nine days left, and several of them are holidays. On December 31, 2026, GetFeedback Direct retires. Surveys stop collecting answers, and the mappings that write answers back to Salesforce stop working.

That is not just a tooling change. Every renewal check-in, every post-case survey and every onboarding pulse your team set up goes quiet on the same day. The customers who would have told you something was wrong in January will tell nobody. Some of them will simply leave.

Feedback is only worth what you do with it. A survey that stops sending cannot even give you the chance.

## Why native to Salesforce matters more than which tool you pick

When a feedback tool lives outside Salesforce, every answer has to travel back in through a connector. Connectors break, field mappings drift, and someone has to own the sync. When the vendor retires the product, the connector goes with it, and so does the history you were relying on.

A survey app that is native to Salesforce works differently. The survey, the answer and the follow-up are all Salesforce records. Answers land on the Account, Contact, Case or Opportunity that triggered them, under your existing security and sharing rules. There is no sync to maintain, and your data never leaves your org.

So the real question for this switch is not "which tool looks like GetFeedback?" It is "where should our customer feedback live for the next five years?" For a Salesforce team, the answer is: in Salesforce.

## The switch plan: nine days, twelve checks

**Days 1 to 3: take stock.** List every active survey, who gets it and what sends it. Note each Salesforce mapping: which field or record each answer writes to. Export your response history to CSV before December 31. Name one owner for the switch and one for low scores.

**Days 4 to 6: rebuild and test.** Rebuild each survey from a template and keep the question wording, so your trend lines stay comparable. Re-create each trigger: a Case closing, an Opportunity changing stage, a renewal date. Map answers to the same fields. Send test surveys to your own team in a sandbox.

**Days 7 to 9: go live.** Switch the new surveys on in production one at a time. Turn on follow-ups so every low score gets an owner and a due date. Check that the first live answers land on the right records. Then turn off the old surveys and uninstall once your export is safe.

One rule above all: keep the question wording and scales the same. Change them during a switch and your before and after scores stop being comparable.

## Your free gift: the GetFeedback switch checklist

We put the whole plan on one page you can print and tick off, with the twelve checks, the dates and what to keep the same.

**[Download the GetFeedback switch checklist (PDF)](https://npssurveys.com/files/newsletter/gifts/issue-03-getfeedback-switch-checklist.pdf?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03)**

## How to do it in Salesforce

[Image: assets/product/auto-focus.webp]

In NPS Survey CX OS, each step of the plan maps to something you already have:

1. **Start from a template.** Ready-made NPS, CSAT and effort surveys mean you edit wording instead of building from scratch.
2. **Pick the trigger.** A Case closing, an Opportunity stage or a date such as 60 days before renewal. The survey sends itself when it happens.
3. **Keep the answer on the record.** Each response saves to the Contact and to the record that triggered it, so account teams see it where they already work.
4. **Close the loop.** A detractor or low CSAT opens a follow-up with an owner and a due date, and can alert the team in Slack or Teams.

It is 100% native, security reviewed and rated 5.0 on AppExchange, and you can try all of it free for 15 days.

**Switch before December 31 and we move your surveys for you, free, plus your first month of CX OS Insights free.** [Plan your switch](https://npssurveys.com/?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03#switch)

## Three quick wins for this week

1. **Export first.** Download your GetFeedback response history today. Everything else can wait a day; the history cannot wait past December 31.
2. **Move the survey that hurts most to lose.** For most teams that is the post-case CSAT or the renewal NPS. Get that one live first.
3. **Name the owner of low scores.** Write down who calls back and how fast. A switch is the best moment to make that rule official.

## Over to you

Which GetFeedback survey would your team miss most if it stopped tomorrow? Tell us in the comments. We read every one.

---

### Free for Close the Loop readers

**[The GetFeedback switch checklist: nine days, twelve checks, one page (PDF)](https://npssurveys.com/files/newsletter/gifts/issue-03-getfeedback-switch-checklist.pdf?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03)**

### Close the loop on every customer, inside Salesforce

NPS Survey CX OS is available on Salesforce AppExchange: rated 5.0, security reviewed and 100% native. Works with Slack, Teams and Google reviews.

**[Start your 15-day free trial on AppExchange](https://appexchange.salesforce.com/appxListingDetail?listingId=a0N3A00000FtRTKUA3&tab=e&utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03)**

[npssurveys.com](https://npssurveys.com/?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03) · [YouTube](https://www.youtube.com/@saleshubllc?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03) · [Book a 30-minute demo](https://calendly.com/npssurvey/demo?utm_source=linkedin&utm_medium=newsletter&utm_campaign=ctl_issue03)

**Next issue, January 5:** your 2027 CX roadmap on one page: what to listen to, act on, measure and expand, quarter by quarter.

[End card: files/newsletter/covers/endcard.png, linked to the trial]

*GetFeedback is a trademark of its owner. SalesHub is not affiliated with GetFeedback.*
