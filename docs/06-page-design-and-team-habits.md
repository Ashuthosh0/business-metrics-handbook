# 6. Page design and team habits

Being right is not enough. If nobody looks at the dashboard, the project has failed. Good design makes a small difference, and routine makes a large one.

## Three blocks, top to bottom

| Block | Reader's question | What goes in it |
|---|---|---|
| Top | Is everything fine? | Between four and six main figures, each with a target and the movement against a comparable period |
| Middle | What is different? | Two to four trend lines covering 8 to 13 weeks |
| Bottom | What should I do now? | A brief list of real records: deals that are stuck, invoices that are late, items that did not match |

It is the bottom block that brings people back. From a chart you learn that late balances have grown. From a list you learn which customer to ring.

Above all three, show how old the data is and link to the definitions.

## Pick the dullest chart that works

- **A trend over time:** a line. Skip the row of monthly pies.
- **One group against another:** horizontal bars in order of size. Skip radar charts.
- **How close to target:** the figure, with the target next to it. Skip gauges and dials.
- **Shares of a total:** a table or one stacked bar. Skip the pie cut into nine.
- **Precise values:** a table. Skip the chart with a label on each point.

To keep people from misreading them:

1. Begin every bar at zero.
2. Allow one scale per chart, never two.
3. Dash the line for the period still under way, or omit that period.
4. Back up red and green with a word or a symbol. The reasoning is in the WCAG explanation of [use of colour](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).
5. Let the title say what is shown where possible, for example "Collected cash, by month paid".

Your public website has readers with the same access needs. We cover that in a separate article on [web accessibility for smaller firms](https://hexpilotai.com/blog/ada-website-accessibility-wcag-small-business).

## Give each role its own page

**The owner** needs cash, invoiced value, the pipeline and an operating figure or two. Individual tasks can stay out.

**The sales lead** needs leads, speed of reply, days in stage and deals that have stalled. Margin by client and payroll can stay out.

**Operations** needs jobs due, anything late and the current workload. Where leads came from can stay out.

**Finance** needs overdue sums, work not yet billed and a cash forecast. Call volumes can stay out.

Set access rules on the data, not just on the page. Hiding a chart protects nothing if that person is still able to query the table behind it.

## A three-week first build

This assumes one person working on it part time. Difficult sources may stretch it.

1. **Week one.** Define 5 metrics and reconcile a closed month. You pass when the finance lead accepts the totals.
2. **Week two.** Publish a single page for a single team, with the age of the data on it. You pass when they can find an answer in less than a minute.
3. **Week three.** Turn on two alerts and keep the old report going alongside. You pass when the two agree for a week.

Let the first team use the page for a month before you invite another. People will ask for additions. Run each request through the four scoring questions from [chapter 1](01-pick-the-vital-numbers.md).

## Set an end date for the old report

As long as the monthly spreadsheet arrives, readers will believe it and doubt the new page. Keep both for one cycle, or two, and account for all the differences. Then retire the old one on a date you announced beforehand. What such reports really cost is the subject of [our article on replacing them](https://hexpilotai.com/blog/live-kpi-dashboard-replace-monthly-reports).

## Fifteen minutes a week

Put the page up where all can see it, and follow this agenda:

| Minutes | Question |
|---|---|
| 3 | Is any figure past its limit? |
| 5 | What is the probable reason? |
| 5 | Who will do what, and by which date? |
| 2 | Did the step we agreed last week help? |

Suppose a figure has sat outside its limit for a month and nobody has moved. Then the metric is unimportant or the limit is badly set. Fix whichever it is.

Data errors are not for this meeting. Note them, pass them to the owner and move on.

## When it breaks

Sooner or later it will, and your reaction determines whether readers return.

1. Post a notice on the page before anybody stumbles over the fault.
2. Explain the error, the dates it touched and the time it was put right.
3. Introduce a check that would have found it.

## Early warnings that people are drifting away

- **They export everything to a spreadsheet.** A column or filter is probably missing. Find out what they do with the export, and build that in.
- **Visits tail off after two weeks.** Nothing is being decided with it. Link it to a meeting, or switch it off.
- **Someone has their own private version.** They probably dispute a definition. Sit down with them and resolve it.
- **There is always "just one more chart" to add.** The front page lacks an owner. Appoint one.

Use the [quarterly health check](../templates/quarterly-health-check.md) every three months. When you remove a chart, count it as an improvement.

## Doing it yourself, or not

With a source or two and a little SQL, you can manage this whole handbook alone. Bringing someone in is sensible if you have many sources, no IDs in common, or a dispute that wants a neutral voice. Before they present any chart, your supplier should reconcile a closed month. We publish [the stages our own projects follow](https://hexpilotai.com/process). If you run a shop, our [page for online retailers](https://hexpilotai.com/industries/ecommerce-d2c) names the systems that typically have to be joined up.

Return to the [chapter list](../README.md#contents).
