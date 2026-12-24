---
name: create-vertical-slice
description: "Implement a single use case across its real entry point, business rules and observable result. Use for a new vertical slice or end-to-end feature in an existing application. For a route over existing behavior, use add-api-endpoint."
---

# Create a Vertical Slice

Start with a sentence a caller could verify. Identify the actor, action, initial state, expected result and the most consequential rejected action. Reuse agreed acceptance criteria.

1. Trace a sibling use case from its public entry through registration, authorization, handler, state changes and response to its test. Find the actual composition root. A handler that passes direct tests can still be unreachable.
2. Compare the requested path with that trace. Mark what already works, which rule or adapter is missing and where the change must stop. Keep the module's layout and dependency direction. A slice can span existing folders without introducing a mediator, a new layer or a feature directory.
3. Implement the smallest complete path. Derive identity from trusted context, enforce the transition at its owner and keep related writes within the existing transaction. For reads, preserve scope and projection without adding writes. Follow existing delivery guarantees for any required events.
4. Exercise the registered entry and observe the result independently. On rejection, check that relevant state and effects stayed unchanged. Run the sibling regression and report which boundaries the test actually crossed.

For example, archiving a project may reuse the existing visibility filter. Check whether the archived project disappears from the normal list before adding another filter. A second archive should follow the agreed retry behavior.
