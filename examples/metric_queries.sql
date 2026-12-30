-- Business metrics in SQL, written for SQLite and used by run_metrics.py.
-- A line beginning "-- query:" names the query below it.
-- Amounts are integers in the smallest unit (paise, pence, cents). Dates are ISO strings.
-- The report date arrives as :as_of. Run a query again next year and the answer is unchanged.

-- query: enquiries_by_week
-- Built outwards from a calendar. An empty week therefore appears as 0 and is not lost.
WITH RECURSIVE calendar (first_day) AS (
    SELECT date(:as_of, '-55 days')
    UNION ALL
    SELECT date(first_day, '+7 days') FROM calendar WHERE first_day < date(:as_of, '-6 days')
)
SELECT cal.first_day AS week_from, COUNT(enq.enquiry_id) AS enquiries
FROM calendar cal
LEFT JOIN genuine_enquiries enq
       ON enq.arrived_on >= cal.first_day AND enq.arrived_on < date(cal.first_day, '+7 days')
GROUP BY cal.first_day
ORDER BY cal.first_day;

-- query: win_rate_by_enquiry_month
-- Groups people by the month they enquired and gives each 60 days to buy.
-- A month whose people have not all had that long is labelled "still maturing".
SELECT substr(enq.arrived_on, 1, 7) AS enquiry_month,
       COUNT(*) AS enquiries,
       SUM(dl.won_on IS NOT NULL AND dl.won_on <= date(enq.arrived_on, '+60 days')) AS bought_in_60_days,
       ROUND(100.0 * SUM(dl.won_on IS NOT NULL AND dl.won_on <= date(enq.arrived_on, '+60 days'))
             / COUNT(*), 1) AS win_rate_pct,
       CASE WHEN date(MAX(enq.arrived_on), '+60 days') <= :as_of THEN 'settled' ELSE 'still maturing' END AS status
FROM genuine_enquiries enq
LEFT JOIN deals dl ON dl.enquiry_id = enq.enquiry_id
GROUP BY enquiry_month
ORDER BY enquiry_month;

-- query: billed_and_banked
-- Bills and receipts follow different dates. Each is totalled alone, then the totals meet.
WITH billed AS (
    SELECT substr(issued_on, 1, 7) AS month, SUM(amount) AS total FROM invoices GROUP BY month
), banked AS (
    SELECT substr(paid_on, 1, 7) AS month, SUM(amount) AS total FROM payments GROUP BY month
), all_months AS (
    SELECT month FROM billed UNION SELECT month FROM banked
)
SELECT am.month, COALESCE(bi.total, 0) / 100.0 AS billed, COALESCE(ba.total, 0) / 100.0 AS banked
FROM all_months am
LEFT JOIN billed bi ON bi.month = am.month
LEFT JOIN banked ba ON ba.month = am.month
ORDER BY am.month;

-- query: billed_total_wrong
-- A DELIBERATE MISTAKE: settle an invoice in two instalments and it is added twice.
SELECT SUM(inv.amount) / 100.0 AS billed
FROM invoices inv LEFT JOIN payments pay ON pay.invoice_id = inv.invoice_id;

-- query: late_money_by_age
WITH outstanding AS (
    SELECT inv.invoice_id, inv.due_on,
           inv.amount - COALESCE((SELECT SUM(pay.amount) FROM payments pay
                                  WHERE pay.invoice_id = inv.invoice_id AND pay.paid_on <= :as_of), 0) AS unpaid
    FROM invoices inv
    WHERE inv.issued_on <= :as_of
)
SELECT CASE WHEN julianday(:as_of) - julianday(due_on) <= 30 THEN '1-30 days late'
            WHEN julianday(:as_of) - julianday(due_on) <= 60 THEN '31-60 days late'
            ELSE 'more than 60 days late' END AS lateness,
       COUNT(*) AS invoices, SUM(unpaid) / 100.0 AS unpaid
FROM outstanding
WHERE unpaid > 0 AND due_on < :as_of
GROUP BY lateness
ORDER BY lateness;

-- query: wins_missing_correct_invoice
-- Cross-check between sales and finance: a win should lead to a bill of equal value.
SELECT dl.deal_id, dl.won_on, dl.amount / 100.0 AS agreed_value,
       inv.amount / 100.0 AS billed_value,
       CASE WHEN inv.invoice_id IS NULL THEN 'never billed' ELSE 'different value' END AS finding
FROM deals dl
LEFT JOIN invoices inv ON inv.deal_id = dl.deal_id
WHERE dl.won_on <= date(:as_of, '-3 days')          -- finance gets three days to act
  AND (inv.invoice_id IS NULL OR inv.amount <> dl.amount)
ORDER BY dl.deal_id;

-- query: enquiry_slump_alert
-- Sets the latest 7 days against a typical week, taken from the 4 weeks before them.
-- Says nothing if a typical week is under 10, since low counts swing on their own.
WITH latest AS (
    SELECT COUNT(*) AS total FROM genuine_enquiries WHERE arrived_on > date(:as_of, '-7 days') AND arrived_on <= :as_of
), typical AS (
    SELECT COUNT(*) / 4.0 AS total FROM genuine_enquiries
    WHERE arrived_on > date(:as_of, '-35 days') AND arrived_on <= date(:as_of, '-7 days')
)
SELECT latest.total AS latest_7_days, typical.total AS typical_week,
       CASE WHEN typical.total < 10 THEN 'too small to say'
            WHEN latest.total < 0.6 * typical.total THEN 'RAISE ALERT' ELSE 'normal' END AS verdict
FROM latest, typical;

-- query: data_age
SELECT system, loaded_at,
       CAST(ROUND((julianday(:as_of || ' 23:59:59') - julianday(loaded_at)) * 24) AS INTEGER) AS age_hours,
       CASE WHEN (julianday(:as_of || ' 23:59:59') - julianday(loaded_at)) * 24 > limit_hours
            THEN 'OUT OF DATE' ELSE 'fresh' END AS verdict
FROM load_log ORDER BY system;
