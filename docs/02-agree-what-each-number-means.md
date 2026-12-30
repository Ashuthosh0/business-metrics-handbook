# 2. Agree what each number means

According to marketing there were 412 leads. According to sales there were 361. Neither team made a mistake: each counted something different. Software cannot settle that. A page of wording that everyone has accepted can.

## The anatomy of a definition

Take "qualified leads per week". A full definition covers five points:

1. **The unit.** What does a single row stand for? Here, one person, and not one form submission.
2. **What gets in.** The person has a budget and a date, and sales has confirmed both.
3. **What stays out.** Existing customers, suppliers, people looking for work and tests by staff.
4. **The date.** Which day puts it into a week? The day it was marked qualified. The day it came in does not count.
5. **The deciding system.** The CRM, in the field "qualified on".

Fill in one [metric agreement sheet](../templates/metric-agreement-sheet.md) per metric. Expect the date to take up most of the hour. It deserves to.

## Which date do you mean?

A single sale may have six of them: when the customer enquired, qualified, signed, was invoiced, paid and received the work. Say "November sales" and each date gives another answer.

**Hypothetical example.** The customer signs a 10,000 deal on 28 November. The invoice goes out on 2 December and the money comes in on 15 January.

| Month | Signed | Invoiced | Collected |
|---|---|---|---|
| November | 10,000 | 0 | 0 |
| December | 0 | 10,000 | 0 |
| January | 0 | 0 | 10,000 |

Every column is right. Trouble begins when a chart says only "Sales" and leaves readers to guess the column. Name it in the chart title: *Signed*, *Invoiced* or *Collected*. Accountants use "revenue" in a specific sense, and none of the three matches it automatically, so check with yours before you print the word.

## Decide the awkward cases early

Wherever a metric counts money or people, somebody needs to answer these:

| Topic | What to settle |
|---|---|
| Repeat enquiries | Someone gets in touch twice in one week. Count one, or two? |
| Returning customers | They come back a year later. Are they new, or existing? |
| Cancellations | A won deal falls through. Do you alter the earlier month? |
| Refunds | Do they come off the month of the refund, or of the original sale? |
| Tax | Is it in the figure, or not? |
| Currency | If you have several, which day's rate applies? |
| Calendar | What day begins the week, and in which time zone does a day finish? |
| Tests | What marks a record as a test? |

Put all the answers in writing. Pay special attention to those that feel too obvious to note, since they produce the lengthiest disputes.

You may find the CRM has three entries for every person, which makes "someone gets in touch twice" impossible to judge. Fix that before going on. It belongs to the wider job of [pipeline housekeeping in the CRM](https://hexpilotai.com/solutions/crm-pipeline-automation).

## A rate is two definitions in one

Divide one count by another and you have a conversion rate, but only if both counts are about the same people.

**The quick way** takes November's sales over November's leads. The groups do not match, since the people who bought in November had enquired in October.

**The sound way** starts with everyone who enquired in November and asks what share had bought within 60 days. This is correct. The price is a wait of 60 days for the final answer.

To judge whether something is working, choose the sound way, and tag the newest groups as incomplete so that no one is alarmed. It is the method used by `win_rate_by_enquiry_month` in the [example queries](../examples/metric_queries.sql).

The quick way is acceptable for speed if its label tells the truth: "sales per 100 leads, same month".

## Percentages cannot be averaged

**Hypothetical example.** Branch A turns 200 leads into 20 sales, a rate of 10%. Branch B turns 10 leads into 5 sales, a rate of 50%.

- Average the two percentages and you get 30%.
- Divide all sales by all leads, 25 / 210, and you get **11.9%**. This is the real rate.

So keep both halves of every rate in storage. Sum each half separately and leave the division until the end.

## Admit the blind spots

Give each sheet one frank sentence about what the metric misses. Two examples: "Only calls to the main number are included." "Whoever picks up the phone chooses the source, so it is a rough guide."

This is cheap insurance. A reader who stumbles on a strange figure sees that you knew about it. Without the note, they may decide the whole page is unreliable.

## Name an owner and keep versions

- Pick one person to sign off changes. What they need is enough standing to close a debate. SQL is optional.
- Record when each change happened and why.
- After a change, either rework the earlier figures or mark the chart with a line at that point. Two meanings must never blend without a sign.
- Let readers click from the chart to its definition.

The same goes for code: one home for each rule. Our example has a view called `genuine_enquiries`, which filters out tests by staff. All the queries depend on it, so a single edit there updates every chart.

Agreed vocabulary pays off elsewhere too. Ask a sales team and a support team what "contacted" or "resolved" means and you will hear the same muddle, which comes up in our article about [AI agents that resolve support tickets](https://hexpilotai.com/blog/ai-customer-support-agent-resolve-tickets). Need a base to work from? Borrow the everyday terms in [our glossary](https://hexpilotai.com/glossary) and adjust them for your business.

Continue to chapter 3: [connect your systems](03-connect-your-systems.md).
