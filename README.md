# Python Assignments

Hands-on Python assignments completed during training. Each day is organised into three independent sets with runnable source code, sample output, and short supporting notes where required.

## Topics Covered

- Conditional logic, loops, functions, type hints, and formatted output
- Object-oriented programming: inheritance, abstraction, composition, enums, and polymorphism
- Data classes, named tuples, protocols, dunder methods, and `Final`
- String processing, text-report generation, validation, and de-duplication
- Collections, priority queues, generic repositories, iterators, and generators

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
    ├── Set 1 – Customer Master De-duplication/
    ├── Set 2 – Invoice Text Formatter/
    └── Set 3 – Attendance Report Generator/
└── Day-14/
    ├── Set 1 – Support Ticket Queue/
    ├── Set 2 – Retail Inventory Manager/
    └── Set 3 – Course Waitlist/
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

## Run an Assignment

Requirements: Python 3.10 or later. No external packages are required.

```bash
git clone https://github.com/devadharshini-m-162/Python.git
cd Python
cd "Day-13/Set 2 – Invoice Text Formatter"
python3 main.py
```

Each set contains a `main.py` entry point. Most sets also include `sample_output.txt` and one or more Markdown notes explaining the concept used.

## Notes

- Create a virtual environment if you prefer an isolated Python interpreter; the assignments run with the standard library only.
- Folder names contain spaces and en dashes, so wrap paths in quotes when using a terminal.
- Timing values in performance examples vary by machine and Python version.

## Author

Deva Dharshini — Python training assignments.
