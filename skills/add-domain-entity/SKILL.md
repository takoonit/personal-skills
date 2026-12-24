---
name: add-domain-entity
description: "Introduce a domain entity with identity, lifecycle rules and optional persistence in an existing model. Use when modeling a business object, not for a DTO, database-only migration or API response."
---

# Add a Domain Entity

Read the domain vocabulary, nearest aggregate and its tests. Determine how the object is identified across changes, who owns it and which states are legal. If the request only needs a value or projection, explain the distinction before adding an independent lifecycle.

1. Write down one legal creation, one invalid input and a meaningful transition with its precondition and postcondition. Derive rules from requirements and existing behavior. Avoid inventing constraints for unspecified cases.
2. Use local identity and construction conventions. Put cross-child rules on the aggregate that can see all affected children. Guard mutations before changing state or recording events. Keep transport and storage details in the project's established locations.
3. If persistence is required, trace mapping, keys, relationships and existing rows. Account for the scope of uniqueness and concurrent writes. Use the normal migration workflow and check compatibility with existing data. Rehydration must preserve identity without replaying creation effects.
4. Test through public operations. Check a valid transition and prove a rejected one leaves state intact. For mapped entities, save and reload through a fresh context in an isolated test store and check the relevant constraint. Report any storage behavior still unverified.

For example, a line number unique within an order belongs to that order's rules. A globally unique line number would reject valid orders.
