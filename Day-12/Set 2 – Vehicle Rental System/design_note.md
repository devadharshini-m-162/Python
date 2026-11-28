# Composition versus Inheritance

`Car`, `Bike`, and `Van` inherit from `Vehicle` because each one **is a** vehicle and supplies its own rate and late-fee rules.

`Rental` composes a `Vehicle` and a `Customer` because a rental **has a** vehicle and customer. It calculates billing without making either class inherit from it.

The former God-class responsibilities are separated: `Vehicle` owns pricing rules, `Rental` owns rental billing, and `ReceiptPrinter` owns output. This applies the single-responsibility principle, making each class easier to change and test.
