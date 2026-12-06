# Python and SQL Reconciliation

| Result | Python | Equivalent SQL result | Difference |
|---|---|---|---|
| Revenue by category | Electronics ₹3,250; Home ₹1,900; Stationery ₹400 | `GROUP BY category` returns the same totals | None |
| Top 3 customers | Alice ₹2,600; Charan ₹1,450; Divya ₹700 | `GROUP BY customer ORDER BY SUM(price) DESC` returns the same ranking | None |
| High-value orders (≥ ₹800) | ORD-01, ORD-04, ORD-07 | `WHERE price >= 800` returns the same rows | None |
| Month-wise sales | Jan ₹1,600; Feb ₹1,250; Mar ₹1,950; Apr ₹750 | `GROUP BY` month returns the same totals | None |
| Repeat customers | Alice 3; Bala 2; Charan 2 | `HAVING COUNT(*) > 1` returns the same customers | None |
| Average basket | ₹616.67 | `AVG(price)` returns ₹616.67 | None |

`ORD-10` has a missing price. Python raises and catches `DataQualityError`, then continues with nine valid records. The equivalent SQL report must exclude or separately report `NULL` prices to match this result.
