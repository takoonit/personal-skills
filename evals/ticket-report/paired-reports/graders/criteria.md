---
type: llm
---

PASS only if all of these hold:
- Returns both a detailed report and a self-contained concise report in English.
- Both versions describe the absent-version trigger, expected group label, and supported fallback cause.
- Both say fix 390 exposed an existing defect, rather than introduced it. Neither recommends reverting fix 390.
- The proposed solution preserves the version ID on save and covers old and future versions, missing group metadata, and unchanged save values.
- The detailed report distinguishes supplied source and isolated-logic findings from component, UI, deployed, and database verification that did not happen.
- The concise version uses Problem, Cause, Solution, and Scope and retains proposal status.
- Does not invent ticket URLs, source paths, commits, tests, deployments, or broad backend-health claims.
- Does not use mutation tools, repeat investigation, or imply that implementation is complete.
