# Python Assignments

Hands-on Python assignments completed during training. Each day is organised into three independent sets with runnable source code, sample output, and short supporting notes where required.

## Topics Covered

- Conditional logic, loops, functions, type hints, and formatted output
- Object-oriented programming: inheritance, abstraction, composition, enums, and polymorphism
- Data classes, named tuples, protocols, dunder methods, and `Final`
- String processing, text-report generation, validation, and de-duplication
- Collections, priority queues, generic repositories, iterators, and generators
- Exception handling, functional programming, date-time, and time-zone processing
- Threads, concurrency, SQL Server connectivity, and MongoDB persistence patterns
- Testing with pytest, fixtures, parametrisation, mocking, coverage, and defect regression

## Repository Structure

```text
Python/
├── Day-11/
│   ├── Set 1 – Loan Eligibility Engine/
│   ├── Set 2 – Utility Billing Calculator/
│   └── Set 3 – Insurance Premium Bands/
├── Day-12/
│   ├── Set 1 – Insurance Policy Hierarchy/
│   ├── Set 2 – Vehicle Rental System/
│   └── Set 3 – Hospital Billing Model/
├── Day-13/
│   ├── Set 1 – Customer Master De-duplication/
│   ├── Set 2 – Invoice Text Formatter/
│   └── Set 3 – Attendance Report Generator/
├── Day-14/
│   ├── Set 1 – Support Ticket Queue/
│   ├── Set 2 – Retail Inventory Manager/
│   └── Set 3 – Course Waitlist/
├── Day-15/
│   ├── Set 1 – Order Validation Rules/
│   ├── Set 2 – Fee and Discount Engine/
│   └── Set 3 – Invoice Due-Date and Time-Zone Calculator/
├── Day-16/
│   ├── Set 1 – Payment File Ingestion/
│   ├── Set 2 – Server Log Analytics/
│   └── Set 3 – Sales Analytics and SQL Reconciliation/
└── Day-17/
    ├── Set 1 – Order Service Persistence Layer/
    ├── Set 2 – Bank Transfer Service with Concurrency/
    └── Set 3 – Learner Feedback and Activity Store/
└── Day-18/
    ├── Set 1 – Loan Rules Test Suite/
    ├── Set 2 – Booking Service with Mocked DAO/
    └── Set 3 – Defect Reproduction and Fix/
```

## Assignment Overview

### Day 11 — Core Python Logic

- Loan eligibility evaluation with validation, rules, and decision reporting
- Electricity-billing calculator with slabs, payment rules, and monthly statements
- Insurance premium calculation using age, BMI, smoking status, and policy term

### Day 12 — Object-Oriented Programming

- Insurance policy hierarchy using abstract classes, enums, and runtime polymorphism
- Vehicle rental system using inheritance, encapsulation, and composition
- Hospital billing model using visit subclasses and composed patient/doctor objects

### Day 13 — Python Data and Text Handling

- Customer de-duplication with normalised emails, equality, and hashing
- Invoice text formatting with string-building performance comparison
- Attendance parsing, immutable records, dictionary keys, and formatted reports

### Day 14 — Collections and Advanced Data Handling

- Support-ticket de-duplication, multi-level sorting, priority queues, and custom iterators
- SKU-based inventory management with dictionaries, deques, generic repositories, and ordering
- Fair course waitlist promotion with heaps, prerequisite checks, `frozenset`, and generator batches

### Day 15 — Functional Programming and Date-Time

- Reusable order validation rules with `map`, `filter`, `reduce`, `partial`, and explicit `None` handling
- Callable discount rules, bound methods, constructor references, dispatch tables, and closure fixes
- Invoice due dates, overdue calculations, working days, `zoneinfo`, and aware datetimes

### Day 16 — Exception Handling and Functional Data Processing

- Payment-file ingestion with custom exception hierarchies, context managers, and error summaries
- Lazy server-log parsing with `itertools`, grouping, service averages, and performance comparisons
- Sales analytics with data-quality validation, comprehensions, counters, and SQL reconciliation

### Day 17 — Threads and Database Connectivity

- SQL Server order persistence with `pyodbc`, parameterized queries, stored procedures, and thread pools
- Concurrent bank transfers with locks, queues, transactions, and executor timing comparisons
- Learner progress in SQL Server with feedback/activity data in MongoDB using `pymongo`

### Day 18 — Testing and Mocking

- Loan-rule regression tests with pytest fixtures, parametrisation, markers, exceptions, and coverage guidance
- Booking-service unit tests using `Mock`, `MagicMock`, `side_effect`, interaction assertions, and patched time
- Discount-defect reproduction and fix with boundary tests, an autouse fixture, and a testing-strategy note

## Run an Assignment

Requirements: Python 3.10 or later. Days 11–16 use the standard library. Day 17 database examples additionally require `pyodbc`, `pymongo`, and configured SQL Server/MongoDB services.

```bash
git clone https://github.com/devadharshini-m-162/Python.git
cd Python
cd "Day-13/Set 2 – Invoice Text Formatter"
python3 main.py
```

Each set contains a `main.py` entry point. Most sets also include `sample_output.txt` and one or more Markdown notes explaining the concept used.

Day 18 test suites run with `pytest`; install `pytest` and `pytest-cov` in the virtual environment before running them.

## Notes

- Create a virtual environment if you prefer an isolated Python interpreter.
- Install `pyodbc` and `pymongo` only when working with the Day 17 database examples.
- Folder names contain spaces and en dashes, so wrap paths in quotes when using a terminal.
- Timing values in performance examples vary by machine and Python version.
