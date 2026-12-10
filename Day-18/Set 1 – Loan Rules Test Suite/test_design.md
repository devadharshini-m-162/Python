# Loan Test Design

| Rule | Positive | Negative | Boundary or edge |
|---|---|---|---|
| Age 21–60 | Age 30 approved | Age 20 rejected | 21 and 60 accepted; 61 rejected |
| Income-to-EMI | 20% accepted | Above 40% rejected | Exactly 40% accepted; zero income raises |
| Credit band | 780 is Excellent | 620 is Poor | 300, 650, 700, 750, 900 tested; 901 raises |
| Employment | Salaried accepted | Contract rejected | Self-Employed accepted |
| Existing loans | 1 or 2 accepted | 3 rejected | 2 is the limit |
| Final decision | All rules pass | Any rule fails | Invalid inputs raise before decision |

Coverage measures which statements and branches executed; it does not prove the business rules are correct, that combinations are exhaustive, or that integration behaviour works.
