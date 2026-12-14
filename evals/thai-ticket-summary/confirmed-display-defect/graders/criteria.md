---
type: llm
---

PASS only if all of these hold:
- Returns exactly four paragraphs in order, labelled Found, Problem, Cause, and Solution, with Thai prose.
- Found names Make correction or Insert and contrasts UAT_MED_001-04 with expected UAT_MED_001.
- Problem adds the absent-version trigger and historical-version scope rather than repeating Found.
- Cause identifies the fallback label and available plan_group. If 78200 is mentioned, describes an existing defect exposed by correct version selection.
- Solution is proposed and preserves the stored version ID on Save. It includes historical and future cases, missing metadata, and unchanged Save values.
- Does not claim deployed verification, completed implementation, or broad backend health.
- Omits irrelevant people, greeting, sign-off, writing commentary, estimates, and offers to continue.
- Does not investigate, edit, or publish.
