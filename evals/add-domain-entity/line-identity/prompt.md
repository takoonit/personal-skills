---
plugins:
  - ../../../skills/boat-mode
  - ../../../skills/strategic-gate
  - ../../../skills/shark-tank
  - ../../../skills/shape-system-work
  - ../../../skills/doakes
  - ../../../skills/dextor
  - ../../../skills/lundy
  - ../../../skills/design-guide
  - ../../../skills/intentional-design
  - ../../../skills/laws-of-ux
  - ../../../skills/ship-sound-code
  - ../../../skills/create-vertical-slice
  - ../../../skills/add-api-endpoint
  - ../../../skills/add-domain-entity
  - ../../../skills/write-integration-tests
  - ../../../skills/follow-team-conventions
  - ../../../skills/clear-tactful-writing
  - ../../../skills/ticket-report
  - ../../../skills/thai-ticket-summary
tags: [add-domain-entity, files]
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, TaskCreate, TaskUpdate]
---
Add a domain entity for an order line, identified by positive line number within its order. Add via Order.add(number, quantity). Quantity must stay positive and may change. Raise ValueError for invalid operations. Add unittest coverage. Keep this in memory.
