# Inheritance Used Wrongly

A wrong design would make `Patient` inherit from `Visit`, for example `class Patient(Visit)`. A patient is not a visit: one patient can have many visits, and a visit belongs to one patient.

The composition-based design stores a `Patient` and a `Doctor` inside each `Visit`. This correctly models the HAS-A relationship and keeps billing rules in the visit subclasses.
