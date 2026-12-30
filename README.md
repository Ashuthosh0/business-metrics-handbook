# Business Metrics Handbook: Build a KPI Dashboard Your Team Trusts

Two people bring two different sales figures to the same meeting, and the hour goes on deciding who is right. This handbook is for the manager who is fed up with that, and for the analyst or developer asked to end it. It walks through picking KPIs, agreeing what they mean, combining systems without counting anything twice, refresh times, alerts and getting the page used. You also get SQL that runs in ten seconds, a sheet for writing definitions and a quarterly check.

[HexPilot AI](https://hexpilotai.com) maintains it. Our own work includes [dashboards fed by CRM, sales and finance systems](https://hexpilotai.com/solutions/live-analytics-dashboard).

## Is a live dashboard right for you yet?

Three things should be true first:

- Somebody can list the decisions the page will affect and say who takes them.
- The underlying records are maintained. If nobody updates the CRM, no chart will rescue it.
- A single named person will look after the definitions and read the figures weekly.

Hold off if one tool already contains every figure you need, because its built-in reports will do. Hold off too if you look at results monthly and take no action between times. A neat sheet once a month covers that.

Poor drawing is seldom what kills a dashboard. The usual causes are one word with two meanings in two teams, or a data load that stopped without anybody spotting it. So settle meaning and trust at the beginning, and leave charts until the end.

## Contents

**The six chapters**

1. [Pick the vital numbers](docs/01-pick-the-vital-numbers.md): sorting figures that alter decisions from figures that are merely nice to have.
2. [Agree what each number means](docs/02-agree-what-each-number-means.md): what is in, what is out, and which date applies.
3. [Connect your systems](docs/03-connect-your-systems.md): which record wins when two disagree, and how to link them.
4. [Honest SQL queries](docs/04-honest-sql-queries.md): stopping doubled totals and disappearing zeros.
5. [Data freshness and alarms](docs/05-data-freshness-and-alarms.md): how often to load, and what deserves an interruption.
6. [Page design and team habits](docs/06-page-design-and-team-habits.md): turning a correct page into one people open.

**Files to take away**

- [Metric agreement sheet](templates/metric-agreement-sheet.md): a single page for every metric, with a sample of the wording.
- [Metrics shortlist](templates/metrics-shortlist.csv): eight sample metrics, each with a target, an owner and something to do.
- [Quarterly health check](templates/quarterly-health-check.md): go through it before launch, then every three months.
- [Metric queries](examples/metric_queries.sql): eight queries with comments. One of them is deliberately wrong.
- [Metrics runner](examples/run_metrics.py): creates sample data, executes the queries and checks the answers.

To see it work, all you need installed is Python 3:

```bash
python examples/run_metrics.py
```

## Where dashboards go wrong

- **Drawing before defining.** Meetings turn into disputes over figures. Get a definition sheet signed before the first chart exists.
- **Averaging percentages from different branches.** The smallest branch gets the same say as the largest. Add up both totals and divide those.
- **Counting brand-new leads in the conversion rate.** The rate looks as if it is always sliding. Set groups side by side only when each has had equal time to buy.
- **Live data for a decision taken once a week.** You pay more and the lines twitch. Let the decision set the refresh rate.
- **Targets invented without past data.** Everything stays red until people stop seeing it. Base limits on how much the figure has varied before.

## The path a number takes

```mermaid
flowchart LR
  crm[CRM records] --> raw[Untouched copies]
  acc[Accounts package] --> raw
  oth[Everything else] --> raw
  raw --> tidy[Tidied tables: tests removed, IDs linked]
  tidy --> met[Metrics, one definition apiece]
  met --> chk[Is it recent, and does it add up?]
  chk -->|Yes| page[Dashboard page]
  chk -->|No| warn[Notice on the page, message to the owner]
  page --> meet[Weekly meeting that ends in a decision]
  page --> alarm[Alert once a limit is passed]
```

Teams tend to leave out the checking stage. When they do, a load that broke yesterday turns up on screen looking like real news.

## Eight habits of a trusted dashboard

1. **Tie every metric to an action.** Nobody would respond if it moved? Then it does not belong.
2. **Hold the front page to between eight and twelve metrics.** Put the others one click away.
3. **Write each definition once, in a single location,** and make every chart use it.
4. **Print the data's age beside the figures** where readers will see it.
5. **Total each table first, join second.** Doing it the other way round is how double counting normally starts.
6. **Plot the zeros.** On a line chart, a week with no activity and a week with no data are indistinguishable.
7. **Label periods that are still running.** On the 9th, the current month always appears to be "down".
8. **Give each alert a person and an opening move.** Without both, it is just noise.

## Learn more

**Reference material from the source**

- Tool manuals: [Metabase docs](https://www.metabase.com/docs/latest/), [refreshing data in Power BI](https://learn.microsoft.com/en-us/power-bi/connect-data/refresh-data) and [freshness options in Google's reporting tool](https://docs.cloud.google.com/looker/docs/studio/manage-data-freshness)
- The standard text on fact and dimension tables: [the Kimball Group's techniques](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/)
- Automated checking, as many teams do it: [data tests in dbt](https://docs.getdbt.com/docs/build/data-tests)
- Rankings and running totals: [window functions in SQLite](https://www.sqlite.org/windowfunctions.html)

**Articles we have written**

- [What a month-end report costs you in delay](https://hexpilotai.com/blog/live-kpi-dashboard-replace-monthly-reports)
- [Stale deals and the forecasts built on them](https://hexpilotai.com/blog/crm-pipeline-automation-stale-deals-forecast)
- [Tracing the point at which site visitors give up](https://hexpilotai.com/blog/why-website-visitors-dont-convert-audit)
- [Timing your first reply to an enquiry](https://hexpilotai.com/blog/speed-to-lead-60-second-response-ai)
- [Sales and automation vocabulary in simple words](https://hexpilotai.com/glossary)

**Your sector.** We describe the day-to-day work that sits behind the figures for [online shops](https://hexpilotai.com/industries/ecommerce-d2c), [fitness studios and gyms](https://hexpilotai.com/industries/gyms-fitness), [medical clinics](https://hexpilotai.com/industries/medical-clinics), [places to eat](https://hexpilotai.com/industries/restaurants) and [property agents and developers](https://hexpilotai.com/industries/real-estate).

## Suggest a change

Found an error, or written a query others could use? Please send it in, and make sure it runs against the sample data. We checked the vendor limits in December 2026. Open an issue with a source link if one of them is no longer right.

## Who maintains this

HexPilot AI is based in India. It is an automation agency, and its clients can be anywhere in the world. You can build a working first version from these files without any help. Should your systems contradict each other and you want someone else to take a look, [write us a few lines about it](https://hexpilotai.com/contact).

## Licence

The writing and templates are CC BY 4.0, and the code is MIT. [LICENSE.md](LICENSE.md) has the details.
