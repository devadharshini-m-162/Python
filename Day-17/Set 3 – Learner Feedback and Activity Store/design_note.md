# SQL and MongoDB Responsibility

SQL Server owns structured enrolment and learner-progress data because joins, constraints, and consistent relational updates are important. MongoDB owns feedback and activity documents because their fields can evolve and activity records can expire automatically.

The unique MongoDB index prevents duplicate feedback keys. The TTL index removes activity logs after 90 days. Production connection code should use short timeouts, bounded retries, and a custom exception; connection strings containing passwords must never be written to logs.
