# Defect Reproduction and Test Strategy

The original defect applied the combined discount as a second percentage after subtracting coupon and loyalty discounts. The regression test locks the correct single application to the original price and verifies the 30% cap.

The fixed implementation calculates the combined percentage once, caps it, and records the applied rules. The autouse fixture clears shared state before every test so one test cannot leak applied-rule data into another.

Manual testing is useful for exploratory usability, visual coupon messages, and unusual customer workflows. Automated tests are better for repeatable discount combinations, boundaries, caps, and exception paths. Performance testing belongs in a separate test stage using large baskets and concurrent checkout requests; it should measure latency and throughput rather than replace unit tests.
