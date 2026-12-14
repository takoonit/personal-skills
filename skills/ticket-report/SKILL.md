---
name: ticket-report
description: Write a detailed defect investigation report, a concise problem-and-solution summary, or both from available ticket findings. Use for proper reports, ticket re-summaries, and paired long and short versions. This is a reporting skill, not an implementation or publishing workflow.
---

# Ticket report

Turn the available ticket details and investigation findings into two consistent report formats. Use the current conversation first. Preserve the user's scope decisions and corrections.

## Select the output

- For "proper report", "full report", or "detailed report", return the detailed version.
- For "re-summary", "summarize the ticket problems and solution", or "short version", return the concise version.
- For "both versions", or an invocation without a format preference, return the detailed version followed by the concise version.
- Follow an explicitly requested language. Otherwise use the current conversation's language. Preserve UI labels, identifiers, and code values exactly.
- If the user requests the specific Thai Found, Problem, Cause, Solution format, use the installed `thai-ticket-summary` skill instead. If it is unavailable, follow that requested format directly. Do not require it for this skill's two formats.

## Establish one set of findings

Before drafting, separate these facts in your reasoning. Do not print a planning worksheet.

- Ticket identity and its actual URL, if supplied or read.
- Reported action, trigger, actual result, expected result, and affected cases.
- Confirmed mechanism, supporting sources, and unresolved hypotheses.
- Relationship to an earlier change, when relevant.
- Smallest proposed solution, behavior that must remain intact, and regression coverage.
- Verification actually performed, its results, and its limits.
- Implementation status and any material open decision.

Derive both versions from these findings. The short version may omit supporting detail but must preserve the conclusion, uncertainty, scope, and completion status.

This is a writing task. Reuse the available findings without repeating an investigation or requiring new access. When evidence is insufficient, mark the missing conclusion as unconfirmed. Perform additional investigation only when requested. Do not edit code, publish tracker comments, create tickets, open PRs, or deploy as a side effect of reporting.

## Detailed version

Write a self-contained report that a reader can assess without opening the chat history. Aim for roughly 400 to 700 words when the evidence warrants that length. Do not pad a small ticket.

Open with the ticket ID and title, linked when its actual URL is known. State the conclusion early. Use these sections in this order, omitting a conditional section only when it has nothing material to say.

1. **Reported behavior.** Name the screen or action, trigger, actual result, expected result, and affected cases. Distinguish the ticket's report from your own reproduction.
2. **Root cause.** Explain the supported causal chain from the trigger to the symptom. Include the relevant field, component, or short code excerpt only when it helps explain the mechanism. If the cause remains unknown, title this section "Cause not yet confirmed" and state the strongest supported finding.
3. **Relationship to the earlier change.** Include only when the user asks about an earlier fix or its history matters. Distinguish a newly introduced defect, an existing defect exposed by a correct change, and an unconfirmed relationship. Cite actual diffs or history for a confirmed conclusion. Timing alone is insufficient.
4. **Verification performed.** State what was inspected or executed, the tested cases, and the observed results. Explicitly distinguish source inspection, isolated logic reproduction, component tests, local UI checks, and deployed verification. State material checks not performed. If no new verification occurred, say the report uses supplied findings.
5. **Recommended correction and acceptance criteria.** Describe the smallest supported fix. Name behavior that must remain intact and observable regression cases. Include the reported trigger, other cases reached through the same mechanism, and relevant fallback behavior. Keep a proposed fix in the future or proposal tense unless completion is evidenced.
6. **Disposition.** State the ticket scope, current implementation status, and any necessary next action or unresolved decision. Mention excluded systems or earlier tickets only when this prevents a likely scope misunderstanding.

Use sentence case headings. Keep history and code detail proportional to the decision. Link each consequential technical finding to a source already read when a usable source exists. Never invent paths, line numbers, commit IDs, dates, test results, or links. Clearly attribute supplied findings when you have not verified them yourself.

## Concise version

Return four short paragraphs with these exact labels. The labels are intentional and take precedence over general guidance against inline headings.

**Problem:** State the affected action, actual versus expected behavior, and the condition or cases that trigger it.

**Cause:** Explain the supported mechanism. If relevant, say whether an earlier fix introduced the defect or exposed it. Preserve uncertainty when that relationship or the cause is unconfirmed.

**Solution:** State the smallest proposed correction, the behavior to preserve, and meaningful regression coverage.

**Scope:** State where the fix belongs and its implementation status. Mention excluded systems or earlier tickets only when supported and useful.

Aim for roughly 100 to 180 words. Use less when the ticket is simple. Keep exact example values when they make the problem easier to understand. Omit detailed chronology, code blocks, investigation narration, and redundant citations. Retain a source or a limitation when removing it would overstate the conclusion.

When returning both versions, put a separator between them and make the concise version understandable on its own.

## Evidence and wording rules

- A source-level reproduction is not proof of current deployed behavior.
- A successful test proves only the cases and code revision it exercised.
- Do not declare a backend, cache, or dataset faultless from frontend evidence. Attribute such exclusions to supplied findings unless independently verified.
- If an earlier fix correctly changed stored data, distinguish that intended behavior from a later display or consumer defect. Do not recommend reverting it without evidence that its behavior is wrong.
- Do not copy a diagnosis or fix from a previous ticket into a new one. Format is reusable. Findings are ticket-specific.
- State proposed, implemented, tested, and deployed status accurately. "No changes made" is appropriate only when supported by the session.
- Do not add estimates, owners, commitments, or approval requests unless asked or necessary to explain a real blocker.
- Write direct sentences. Omit greetings, praise, writing commentary, generic conclusions, and offers to continue. Avoid long dashes.

## Check before returning

Read the report as someone who has not seen the investigation.

- Does the reader know what happens, when it happens, and what should happen instead?
- Does every confirmed cause or historical conclusion have evidence, with uncertainty preserved elsewhere?
- Does the solution address the stated mechanism while preserving required behavior?
- Do the acceptance criteria cover the reported case and meaningful related cases?
- Is the verification boundary clear, with no claim that unperformed work passed?
- If both versions are present, do they agree on cause, scope, status, and remaining uncertainty?

For example, if history proves that an unmatched-option label predates a version-selection fix, both versions must call it an existing display defect exposed by that fix. Preserve the stored version ID in the proposed solution. If history was not checked, both versions must leave the earlier fix's responsibility unconfirmed.
