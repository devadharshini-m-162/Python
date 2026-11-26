# Edge Cases and Type Conversion Handling

| Case | Interpreter behaviour without handling | What this program does |
|---|---|---|
| `int("forty")` | Raises `ValueError` because letters cannot become an integer. | Catches `ValueError`, prints an explanation, and continues. |
| `int("")` | Raises `ValueError` because an empty string has no numeric value. | Catches `ValueError`, prints an explanation, and continues. |
| Age below 18 or above 70 | The applicant is outside the permitted age range. | Marks the applicant ineligible; premium remains `0.00`. |
| Term below 1 or above 30 | The policy term is not valid. | Marks the applicant ineligible; premium remains `0.00`. |
| Zero/negative weight or height | BMI cannot be calculated safely. | Marks the applicant ineligible before BMI division occurs. |

The sample list contains Hari, aged 72, to demonstrate the batch-validation `break`. The `for`-loop `else` runs only when every applicant passes validation.

## Operator Precedence Used

- `height_m ** 2` is evaluated before division in the BMI formula because exponentiation has higher precedence than division.
- In `18 <= age <= 70 and 1 <= policy_term <= 30`, the comparisons are evaluated before `and` combines them into one eligibility result.
- In the discount rule, `and` is evaluated before `or`; parentheses make the intended two discount choices explicit.
- In `(base_premium * loading_percent / 100)`, multiplication and division run left to right inside parentheses before the loading is added to the final premium.
