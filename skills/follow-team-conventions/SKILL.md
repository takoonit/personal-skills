---
name: follow-team-conventions
description: "Infer and apply a team's coding conventions to a scoped change or review. Use when asked to match repository style, architecture or testing patterns. For setting new standards or changing CI policy, use ship-sound-code."
---

# Follow Team Conventions

Locate the target files and their governing instructions. Check scoped formatter, compiler and lint settings, CI commands, contribution guidance and architecture decisions. Check whether a file is generated before editing it.

1. Compare recent maintained siblings serving the same role in the same module. Trace one to its tests. Distinguish enforced rules, documented decisions and inferred patterns. A passing formatter says little about error handling or dependency direction.
2. Resolve differences by scope and authority. Check the effective configuration for the target path. Prefer applicable explicit rules over incidental style. If guidance and a required check conflict, identify the exact conflict and continue independent work without weakening checks.
3. Apply the relevant naming, placement, dependency, error and testing patterns to the requested diff. Preserve public behavior on style-only changes. Leave unrelated drift alone. For review-only requests, give file-specific findings and evidence without edits.
4. Run the project's scoped checks and inspect the diff for incidental churn. Report material exceptions, the source for disputed choices and remaining verification gaps. Do not turn a single example into a new team policy.

For example, a legacy controller may return raw errors while current routes use a shared mapper. Check the local contract tests before copying either pattern.
