# Open/Closed Principle

`HomePolicy` extends the abstract `Policy` class and supplies its own `calculate_premium()` method. The report loop stores every policy as `Policy` and calls the same method, so no existing policy class or report logic needed to change when Home insurance was added.
