# Naive and Aware Datetimes

A naive datetime has no time-zone information, so it cannot safely identify an instant across regions. An aware datetime contains a `tzinfo` value; this assignment stores invoice timestamps in UTC and converts them with `astimezone()` for Kolkata and New York.

The example covers five invoice-date cases, a normal weekday, a weekend plus supplied holiday, and a holiday boundary. The due-date calculation adds 30 days, while overdue days never returns a negative value.
