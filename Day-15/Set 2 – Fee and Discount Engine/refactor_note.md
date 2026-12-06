# Procedural and Refactored Comparison

The procedural function uses separate `if` statements to apply discounts. The refactored version uses callable `DiscountRule` instances and `reduce`, applying the same rules in the same sequence.

Each percentage is calculated from the remaining fee, so order matters. The output records early-bird, sibling, then scholarship application order.

Lambdas made in a loop capture the variable by reference, so the unfixed functions all return the final loop value. The corrected lambda uses a default argument (`number=number`) to bind the current value.
