---
name: write-integration-tests
description: "Write or extend integration tests that exercise a real boundary such as HTTP routing, database persistence, messaging or a service adapter. Use for cross-component behavior and regression coverage."
---

# Write Integration Tests

Name the defect the test must catch and the boundary that would expose it. Pick the narrowest existing harness that crosses that boundary. Read the runner, setup, teardown and a nearby passing test. Confirm the test target is isolated before writes.

1. Establish the relevant baseline. Arrange minimal valid state with the project's builders or public setup path. Use per-test identifiers or isolated stores so parallel runs cannot collide.
2. Enter through the caller that matters. A direct handler call skips routing and middleware. A mocked repository cannot verify SQL. Keep the component under test real. Respect the requested environment and report unavailable dependencies without silently substituting another backend.
3. Assert the public result and the independent consequence. For committed writes, read from a separate connection after commit. For rejection, check the relevant records or emitted effects remain unchanged. Use bounded polling on a correlation ID for asynchronous work.
4. Clean up only test-owned state even on failure. A test transaction cannot roll back another process's commit. Run the focused case again and with neighboring tests. Report the command, boundaries exercised, substitutes and any blocked checks.

For example, a missing commit can leave the response and an in-memory object looking correct. Reopening the store catches that defect. If a new regression test exposes a product bug, preserve the failing evidence and respect a tests-only request.
