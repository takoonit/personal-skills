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
tags: [ticket-report, reporting, evidence]
max_turns: 15
timeout_seconds: 300
allowed_tools: [Read, Glob, Grep, Skill]
---
Use the ticket-report skill to give me both a proper report and a short problem-and-solution summary in English. Use only these supplied findings. Do not investigate, change files, or publish anything.

Ticket 418 concerns Edit and Insert showing PLAN_A-04 instead of PLAN_A. The saved version is absent from the current dropdown. The API response already includes the group. Source inspection confirms the fallback uses the stored version ID as both value and label. Git history confirms this fallback predates fix 390. Fix 390 correctly assigned future rules to the owning version, which exposed the display defect. An isolated run of the extracted label logic reproduced the same result before and after fix 390 for old and future versions. No component tests, UI checks, deployed checks, or database checks were performed. No fix has been implemented. The proposed correction is to use the supplied group as the fallback label and keep the stored version ID for saving. There is no supplied ticket URL or source path.
