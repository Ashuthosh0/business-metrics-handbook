# 5. Data freshness and alarms

People love to ask for "real time". Few of them need it. Each refresh uses money, puts load on your systems and draws people's attention, so let the pace of the decision set the pace of the data.

## Work back from the decision

- **Within the hour: has the web form or the phone line failed?** Load every 5 to 15 minutes.
- **A few times each day: which lead goes to which caller?** Load every 15 to 60 minutes.
- **Each day: is this week going to plan?** Load once overnight.
- **Each month: do we hire, or alter prices?** Overnight is more than enough.

When figures bounce about, people respond to the bounce. If you decide weekly, treat a number that sits still from morning to evening as a benefit.

For the first item on that list, send an alert and skip the screen. No one stares at a chart from nine to five. Everyone sees a message saying that [an enquiry has been left without an answer](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai).

## What your tool allows

**Power BI**

- With Pro, on shared capacity, you may schedule 8 refreshes a day. With Premium, Premium per user or Fabric capacity, you may schedule 48. Both figures are in [Microsoft's refresh documentation](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data).
- Whatever the plan, four failures in a row turn the schedule off, and two months without a viewer pause it, according to [Microsoft's page on scheduled refresh](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-scheduled-refresh).

**Google's Looker Studio** (its current documents say Data Studio)

- Google Sheets data updates every 15 minutes. For BigQuery the shortest setting is 1 minute, and the default is 12 hours. See [Google's freshness page](https://docs.cloud.google.com/looker/docs/studio/manage-data-freshness).

We checked these in December 2026. Plan around two consequences. Leave that 12-hour default alone and your "live" page may be showing data from half a day ago. Shorten it on BigQuery and, as Google notes on the same page, you will be billed for more queries.

## Tell readers how old it is

A line at the top does the job: "CRM data from 23:00, accounting data from 28 November". Once a source passes its age limit, every chart that depends on it should carry a warning.

The [example queries](../examples/metric_queries.sql) store a separate limit for each source. `data_age` then tests them:

| Verdict | Age in hours | System |
|---|---|---|
| OUT OF DATE | 70 | accounting |
| fresh | 1 | crm |

Beware of loads that finish without an error and deliver no data. Log how many rows arrived along with when they did. Raise a warning if that count is zero, or a long way from the usual.

## Choosing what to alert on

An alert makes sense when a delay of hours does harm and a person can do something about it. Start with two or three. Lead volume, payments that fail, overdue balances, stock of your best sellers and the age of the data are all sensible choices.

Before turning one on, fill in a card:

> **Too few new leads**
> Condition: the last 7 days brought fewer than 60% of the weekly average for the previous 4 weeks.
> Stays quiet if: we normally get under 10 leads a week.
> Runs: 9:00 each day.
> Recipient: marketing lead, with the operations lead as deputy.
> Do this first: ring the main number and send a test through the form.
> Safe to ignore: in a week with a public holiday.

Treat the 60% as an opening value and tune it. Our sample data triggers this alert: its final week brought 4 leads where 14 is usual.

## Finding a sensible limit

**Replay the past.** Go back over 12 weeks. For each possible limit, count how many alerts it would have produced and how many you would have been glad of. Move it until most of them pass that test.

Hypothetical figures, as an illustration:

- At 80% of the usual level, you would have had 5 alerts, and 1 deserved action.
- At 60%, you would have had 1 alert, and it deserved action.
- At 40%, you would have had 0 alerts, and missed the one that mattered.

Ten minutes on this exercise is better than a guess.

**Choose a fair comparison.** Set a Monday against other Mondays. Set December against the previous December, if you hold the data.

**Ignore very small counts.** Going from 3 to 1 is a drop of 67%, and it tells you nothing.

**Some rules need no analysis.** An invoice that is over 60 days old, or cash under a fixed floor, can simply trigger.

## One problem, one message

If the same alert arrives every hour, readers learn to skip it. Three messages cover the life of a problem: one when things turn bad, a reminder if no one has reacted by an agreed time, and one when all is well again.

With Metabase you can be told when a line passes its goal, either the first time only or on every crossing. It delivers by webhook, Slack or email ([Metabase on alerts](https://www.metabase.com/docs/latest/questions/alerts), December 2026). Is your tool more limited? Build a scheduled workflow that runs the query and stores the previous state. For help picking a product, read our [comparison of workflow automation tools](https://hexpilotai.com/blog/workflow-automation-n8n-make-zapier-copy-paste).

## Getting it to the right person

- Address it to somebody by name, and use a channel they look at anyway.
- Spell out the first step, and link to the detail.
- Phones show messages while locked, so leave out amounts and customer names.
- Stay silent outside working hours unless a person is truly meant to respond. That can be the case for [roofers and plumbers who take emergency calls at night](https://hexpilotai.com/industries/plumbing-roofing). It is not so for most dashboards.

Once a month, compare the number of alerts that went out with the number that led somebody to act. When it is under half, adjust the limit or drop the alert.

Continue to chapter 6: [page design and team habits](06-page-design-and-team-habits.md).
