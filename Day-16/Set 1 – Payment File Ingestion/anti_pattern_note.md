# Exception Anti-Patterns Removed

`except:` is a bare exception handler. It catches unexpected exceptions, including `KeyboardInterrupt` and programming defects, so the code now catches the specific validation and payment exception types first.

An empty exception handler swallows the reason for failure. The ingestion pipeline now writes every rejected row to `audit_log.txt`, counts each error type, and continues with the next row.
