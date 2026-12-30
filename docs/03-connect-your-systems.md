# 3. Connect your systems

No single system holds the whole story. Promises live in the CRM, bills live in accounting and actual money lives at the bank. Before you combine them, settle which one gets the final word on each question.

## One authority per fact

- **A lead came in:** the earliest CRM record. A form tool misses everyone who phoned.
- **A deal was signed:** the e-signature, or a CRM stage backed by evidence. A message from the salesperson is not evidence.
- **An amount was billed:** accounting. Until there is an invoice, what the CRM shows is an estimate.
- **Cash came in:** the bank, or accounting. "Sent" on an invoice does not mean paid.
- **Hours were worked:** payroll or the time system. A project plan only states what someone intended.

If a fact is held in two places, one of them is the authority. The other is useful for checking.

## Prove it against a closed month

Choose a month that is finished. Work out the total in your new model, look up the same total in the original system's report, and account for every gap between them.

| Likely explanation | What the gap looks like |
|---|---|
| A test record, rounding or tax | Minor, and the same every time |
| Another date field, or a different time zone | Clustered around month end |
| Rows repeated by a join | Certain rows are precisely twice what they should be |
| The load halted, or the export has a page limit | The newest rows are absent |
| The source archived or deleted them | The oldest rows are absent |

"Near enough" is only acceptable when you know the reason. Behind a gap of 1% there may be an error of 10% upwards and another of 9% downwards. For every metric, agree how much difference you can live with: perhaps 1% for leads, and zero for cash.

This is a permanent check, not a launch task. In the [example queries](../examples/metric_queries.sql), `wins_missing_correct_invoice` finds deals that were won but have no invoice, or have one for another amount. It protects the dashboard and also turns up work that was never billed. If it keeps finding cases, the handover between teams is leaking. In that situation, [passing deals from the CRM into accounting automatically](https://hexpilotai.com/solutions/workflow-automation) will help more than an extra chart.

## Build in three layers

| Layer | Contents |
|---|---|
| 1. Raw | Each source copied exactly as it came, stamped with the load time, so you can go back to the original when a figure looks odd |
| 2. Clean | Tests taken out, a single date format, a single money unit, keys linked |
| 3. Metrics | The definitions you agreed, as tables or views |

Charts may read layer three and nothing else. When a formula appears inside a chart, push it down to where it belongs.

One PostgreSQL database with three schemas suits a small company. As the data or the number of sources increases, a warehouse built for the job, such as BigQuery, starts to pay for itself. For a trial with fewer than a few hundred thousand rows, a spreadsheet may be good enough as the raw layer.

## Events and things

Nearly everything fits into two sorts of table. The [Kimball Group's published techniques](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/) set out the complete method.

- A **fact table** is a log of what happened: someone enquired, a bill went out, money arrived. It is long, and most of its columns are dates and numbers.
- A **dimension table** is a description of something: a customer, a branch, a product, a member of the sales team, a calendar day. It is shorter and wordier.

Before you make a fact table, complete the phrase "Each row represents one ____." Did you write "or"? Then you have two tables.

**How the sample data fits together**

```mermaid
erDiagram
  ENQUIRIES ||--o| DEALS : "may turn into"
  DEALS ||--o| INVOICES : "gets charged on"
  INVOICES ||--o{ PAYMENTS : "is settled by"
```

Look closely at the bottom relationship. Because an invoice may be settled in several payments, a join between those tables lists the invoice more than once. You can see what that does to a total in [chapter 4](04-honest-sql-queries.md).

## Recognising one customer in two systems

Best method first:

1. **Share an ID.** As each accounting record is created, store the CRM's ID in it. Doing this from the start is simple. Doing it years later hurts.
2. **Use something that is unique anyway,** such as a tax number, or an email address or phone number put into a standard format.
3. **Keep a small matching table by hand** for the few that resist.

Do not write a formula that matches on company names. It might split "Acme (London)", "ACME Limited" and "Acme Ltd" into three customers. A worse result is that it joins two firms that have nothing to do with each other. Where customers mainly use their phones, match on the mobile number. Our article on [linking CRMs for Indian sales teams](https://hexpilotai.com/blog/zoho-crm-leadsquared-automation-india) explains why.

Publish the leftovers as well. It is helpful to read "14 invoices could not be linked to a deal".

## When the source rewrites its past

Most systems keep only the present. The October deal that stood at 10,000 might read 7,000 now, and with that the October pipeline has vanished. Will anyone ever want to know what you were expecting back then? If so, save a **snapshot**: every night, copy the open pipeline to a table along with the date. It costs little, and there is no way to rebuild one later.

Labels shift too. When someone moves to another sales team, choose whether the sales they made last year follow them.

## Keep personal details out

Names are seldom needed to calculate a KPI. Bring across an ID, and let names, message text and health information stay where they are. Restrict access to the raw tables. Delete on a schedule that matches the source system's own rule. For a clinic this matters even more, because everyday bookings carry a lot of private detail, as our page on [patient requests at the front desk](https://hexpilotai.com/industries/medical-clinics) makes plain.

Continue to chapter 4: [honest SQL queries](04-honest-sql-queries.md).
