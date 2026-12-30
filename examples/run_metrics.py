"""Try out metric_queries.sql on an invented company.

    python run_metrics.py          show the result of every query
    python run_metrics.py test     recompute the main results in Python and compare

Nothing to install: only the standard library is used. A fixed random seed
creates the records, so each run gives identical figures. No real business
is described here.
"""
import random
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

REPORT_DATE = date(2026, 11, 30)

TABLES = """
CREATE TABLE enquiries (enquiry_id INTEGER PRIMARY KEY, arrived_on TEXT NOT NULL,
                        channel TEXT NOT NULL, email TEXT NOT NULL);
CREATE TABLE deals (deal_id INTEGER PRIMARY KEY, enquiry_id INTEGER NOT NULL UNIQUE REFERENCES enquiries,
                    amount INTEGER NOT NULL, won_on TEXT, lost_on TEXT);
CREATE TABLE invoices (invoice_id INTEGER PRIMARY KEY, deal_id INTEGER NOT NULL UNIQUE REFERENCES deals,
                       amount INTEGER NOT NULL, issued_on TEXT NOT NULL, due_on TEXT NOT NULL);
CREATE TABLE payments (payment_id INTEGER PRIMARY KEY, invoice_id INTEGER NOT NULL REFERENCES invoices,
                       amount INTEGER NOT NULL, paid_on TEXT NOT NULL);
CREATE TABLE load_log (system TEXT PRIMARY KEY, loaded_at TEXT NOT NULL, limit_hours INTEGER NOT NULL);

-- Staff tests are filtered here and nowhere else. Queries use this view, not the table.
CREATE VIEW genuine_enquiries AS
SELECT * FROM enquiries WHERE email NOT LIKE '%@example.test';
"""


def fill_database(conn):
    dice = random.Random(11)
    conn.executescript(TABLES)
    conn.execute("PRAGMA foreign_keys = ON")
    today, enquiry_id, deal_id = date(2026, 7, 1), 0, 0
    while today <= REPORT_DATE:
        # The final week is deliberately thin, like a week with a faulty web form.
        daily_max = 1 if today > REPORT_DATE - timedelta(days=7) else 4
        for _ in range(dice.randint(0, daily_max)):
            enquiry_id += 1
            from_staff = dice.random() < 0.04
            email = f"person{enquiry_id}@{'example.test' if from_staff else 'example.com'}"
            channel = dice.choice(["web form", "recommendation", "call"])
            conn.execute("INSERT INTO enquiries VALUES (?,?,?,?)", (enquiry_id, today.isoformat(), channel, email))
            if from_staff or dice.random() > 0.45:
                continue
            deal_id += 1
            value = dice.randrange(50_000, 500_000, 2_500)
            decided = today + timedelta(days=dice.randint(5, 75))
            is_win = dice.random() < 0.5
            if decided > REPORT_DATE:
                conn.execute("INSERT INTO deals VALUES (?,?,?,NULL,NULL)", (deal_id, enquiry_id, value))
                continue
            won_on, lost_on = (decided.isoformat(), None) if is_win else (None, decided.isoformat())
            conn.execute("INSERT INTO deals VALUES (?,?,?,?,?)", (deal_id, enquiry_id, value, won_on, lost_on))
            if is_win:
                raise_invoice(conn, dice, deal_id, value, decided)
        today += timedelta(days=1)
    conn.executemany("INSERT INTO load_log VALUES (?,?,?)", [
        ("crm", "2026-11-30 23:00:00", 2), ("accounting", "2026-11-28 02:00:00", 30)])
    conn.commit()


def raise_invoice(conn, dice, deal_id, value, won_on):
    if dice.random() < 0.06:
        return  # the news never reached finance
    charged = value - 5_000 if dice.random() < 0.06 else value  # someone mistyped it
    issued = min(won_on + timedelta(days=dice.randint(0, 3)), REPORT_DATE)
    deadline = issued + timedelta(days=30)
    invoice_id = conn.execute("INSERT INTO invoices (deal_id, amount, issued_on, due_on) VALUES (?,?,?,?)",
                              (deal_id, charged, issued.isoformat(), deadline.isoformat())).lastrowid
    if dice.random() < 0.15:
        return  # the customer has not paid
    instalments = [charged // 2, charged - charged // 2] if dice.random() < 0.3 else [charged]
    for position, instalment in enumerate(instalments):
        received = issued + timedelta(days=dice.randint(5, 35) + 20 * position)
        if received <= REPORT_DATE:
            conn.execute("INSERT INTO payments (invoice_id, amount, paid_on) VALUES (?,?,?)",
                         (invoice_id, instalment, received.isoformat()))


def read_queries():
    """Split the SQL file at its "-- query:" lines into {name: SQL}."""
    source = Path(__file__).with_name("metric_queries.sql").read_text(encoding="utf-8")
    queries = {}
    for section in source.split("-- query: ")[1:]:
        title, _, body = section.partition("\n")
        queries[title.strip()] = body
    return queries


def execute(conn, sql):
    values = {"as_of": REPORT_DATE.isoformat()} if ":as_of" in sql else {}
    result = conn.execute(sql, values)
    return [column[0] for column in result.description], result.fetchall()


def as_text(value):
    if value is None:
        return "-"
    return f"{value:,.2f}" if isinstance(value, float) else str(value)


def show_all(conn):
    print(f"Invented records. Report date: {REPORT_DATE}")
    for title, sql in read_queries().items():
        columns, records = execute(conn, sql)
        table = [columns] + [[as_text(v) for v in record] for record in records]
        sizes = [max(map(len, column)) for column in zip(*table)]
        print(f"\n{title}")
        for line in table:
            print("  " + "  ".join(v.ljust(size) for v, size in zip(line, sizes)).rstrip())


def verify(conn):
    """Work out the main figures from raw rows, with no SQL joins, and compare."""
    queries = read_queries()

    def answer(title):
        return execute(conn, queries[title])[1]

    genuine = [r for r in conn.execute("SELECT enquiry_id, arrived_on, email FROM enquiries")
               if "example.test" not in r[2]]
    window_start = (REPORT_DATE - timedelta(days=55)).isoformat()
    by_week = answer("enquiries_by_week")
    assert len(by_week) == 8
    assert sum(count for _, count in by_week) == sum(arrived >= window_start for _, arrived, _ in genuine)
    assert sum(r[1] for r in answer("win_rate_by_enquiry_month")) == len(genuine)

    invoice_values = dict(conn.execute("SELECT invoice_id, amount FROM invoices"))
    receipts = list(conn.execute("SELECT invoice_id, amount FROM payments"))
    monthly = answer("billed_and_banked")
    true_total = sum(invoice_values.values()) / 100
    assert abs(sum(r[1] for r in monthly) - true_total) < 0.005
    assert abs(sum(r[2] for r in monthly) - sum(a for _, a in receipts) / 100) < 0.005
    inflated = answer("billed_total_wrong")[0][0]
    assert inflated > true_total, "the sample should contain an invoice counted twice"

    deadlines = dict(conn.execute("SELECT invoice_id, due_on FROM invoices"))
    settled = {}
    for invoice_id, value in receipts:
        settled[invoice_id] = settled.get(invoice_id, 0) + value
    late = sum(value - settled.get(i, 0) for i, value in invoice_values.items()
               if deadlines[i] < REPORT_DATE.isoformat()) / 100
    assert abs(sum(r[2] for r in answer("late_money_by_age")) - late) < 0.005
    assert {r[4] for r in answer("wins_missing_correct_invoice")} == {"never billed", "different value"}
    assert answer("enquiry_slump_alert")[0][2] == "RAISE ALERT"
    assert {r[0]: r[3] for r in answer("data_age")} == {"crm": "fresh", "accounting": "OUT OF DATE"}
    print(f"Every metric agrees. True billed total {true_total:,.2f}, inflated by the join {inflated:,.2f}.")


if __name__ == "__main__":
    database = sqlite3.connect(":memory:")
    fill_database(database)
    if sys.argv[1:] == ["test"]:
        verify(database)
    else:
        show_all(database)
