# Film-set date shift (TEST, Harbor & Oak only) — 12/14/26, founder: "yes, move the date forward"
+35 days (weekdays kept; film day is now Thu 12/17/26, set with NOW=2026-12-17T08:40:00) for values dated before 11/25/26:
showings.scheduled_at (12 rows; reminded_3d_at/reminded_1d_at stamped so the reminder job sends nothing), open tasks.due_at (8),
transaction_deadlines.due_on (4), transactions.next_step_due (8), contacts.next_touch_at/last_touch_at (12 contacts), listings.listed_on (5).
To undo: subtract 35 days from the same rows (values now before 12/30/26 in those columns, excluding rows the Walker dated 11/25–12/11).
Nothing deleted. History lines, created dates, share links and offers were not moved.
