# 4. Honest SQL queries

The database will not tell you that your answer is wrong. It only complains about syntax. Below are five ways a clean-running query can deceive you, each of which you can try for yourself.

## Set up in one step

Python 3 is the only requirement. SQLite is part of [the standard library](https://docs.python.org/3/library/sqlite3.html), so there is nothing extra to install.

```bash
python examples/run_metrics.py          # show all the metrics
python examples/run_metrics.py test     # recompute them in plain Python and compare
```

This creates five months of invented enquiries, deals, invoices and payments, and then executes everything in [metric_queries.sql](../examples/metric_queries.sql). A fixed seed drives the random data, so your output should match the figures on this page. We hid some faults in there on purpose: tests by staff, mistyped amounts, a deal nobody billed, one bad week and a load that has gone out of date.

## Trap 1: a join that inflates the total

Nothing looks wrong here:

```sql
SELECT SUM(inv.amount)
FROM invoices inv LEFT JOIN payments pay ON pay.invoice_id = inv.invoice_id;
```

But when a customer pays in two instalments, their invoice comes out of the join as two rows, and SUM adds its full value both times. With the sample data the result is 164,400.00. The right answer is 145,750.00.

You would be reporting 13% too much, with no error message. To prevent it, **total every table separately and join only the totals**. The query `billed_and_banked` is built that way.

A fast check: compare the row count on either side of a join. Did it go up when you thought it would not? Stop there and find out why.

## Trap 2: the week that is not there

`GROUP BY` week can only return weeks it finds in the data. If one had no leads, you get no row, not a zero, and the line on the chart passes smoothly over the hole. Your very worst week is the one nobody sees.

The cure is to begin with the calendar and join the data on to it. `enquiries_by_week` builds its calendar with a recursive query. For anything bigger, store a table with a row for each day, which is also a good home for trading days and public holidays.

These are the closing rows of the sample output:

| Leads | First day of week |
|---|---|
| 14 | 2026-11-10 |
| 15 | 2026-11-17 |
| 4 | 2026-11-24 |

## Trap 3: marking the exam too early

The query `win_rate_by_enquiry_month` gives every month's leads 60 days to buy.

| Status | Month of enquiry | Win rate | Bought within 60 days | Leads |
|---|---|---|---|---|
| settled | 2026-08 | 18.2% | 12 | 66 |
| settled | 2026-09 | 15.6% | 10 | 64 |
| still maturing | 2026-10 | 20.8% | 10 | 48 |
| still maturing | 2026-11 | 6.0% | 3 | 50 |

Hide the status column and November seems catastrophic, when all that is wrong with it is its age. Look at your own past sales to choose the length of the window. It should be long enough to catch most of the people who are ever going to buy.

Keep the sample size in mind as well. With 64 leads, moving from 15.6% to 18.2% takes roughly two sales. That is no reason to restructure a team.

## Trap 4: blanks that spread

SQL uses `NULL` for "we do not know", and anything it touches tends to become unknown too.

| You write | What you get |
|---|---|
| `amount - discount` | `NULL` for each row with no discount recorded. If a blank truly means zero, write `COALESCE(discount, 0)` |
| `WHERE status <> 'lost'` | Rows with a `NULL` status disappear, with no warning |
| `AVG(score)` | The average among people who gave a score. Blanks are left out |
| A `WHERE` condition on the right-hand table of a `LEFT JOIN` | An inner join in disguise. The condition should go in `ON` |

## Trap 5: queries that ask what day it is

Build the current date into a query and its answer changes every time it runs. Nobody can verify it afterwards. Our examples receive the date from outside, through `:as_of`. Want the position last Friday? Supply that date. Tests become possible for the same reason.

There is a limit to this. It is reliable only where the source never overwrites the fact. Deal values and other things that get edited in place call for the nightly snapshots covered in [chapter 3](03-connect-your-systems.md).

## Handling money

- Keep amounts as whole numbers of the smallest unit, for example paise or cents, or use an exact decimal type. Most decimal fractions have no exact floating-point form, so totals slowly go off.
- Do the division by 100 one time only, as the last step.
- Convert before you add different currencies together, and save the exchange rate that you applied.

## Three tests worth automating

A scheduled query is enough to run these, though products like [dbt](https://docs.getdbt.com/docs/build/data-tests) will do it for you. All three are cheap, and between them they find most faults.

1. **No repeats.** In the clean table, each invoice ID occurs once.
2. **No orphans.** All payments point to an invoice you know about.
3. **Totals match.** What you show for the month equals what accounting shows.

With `test`, our script takes it a step beyond that. It works out the main figures again in ordinary Python. Any difference between that and the SQL means at least one is mistaken, which is exactly what you want to discover.

## Taking the queries to PostgreSQL

You can keep the reasoning and swap a few functions.

| Purpose | In PostgreSQL | In SQLite |
|---|---|---|
| Add a week | `x + INTERVAL '7 days'` | `date(x, '+7 days')` |
| Group by month | `date_trunc('month', x)` | `substr(x, 1, 7)` |
| Days between two dates | `a - b`, given date columns | `julianday(a) - julianday(b)` |
| Count rows that match | `COUNT(*) FILTER (WHERE condition)` | `SUM(condition)` |
| Build a calendar | `generate_series` | A recursive query |

In PostgreSQL, store dates as a proper date type and not as text.

Other questions yield to the same approach. Think of [carts won back by an online store](https://hexpilotai.com/solutions/ecommerce-store-development), [website forms that visitors complete](https://hexpilotai.com/blog/website-lead-capture-forms-chat-follow-up), or [proposals a client opened and left unsigned](https://hexpilotai.com/solutions/proposal-agreement-automation). The tables have other names, but the calendar and the time window stay.

Continue to chapter 5: [data freshness and alarms](05-data-freshness-and-alarms.md).
