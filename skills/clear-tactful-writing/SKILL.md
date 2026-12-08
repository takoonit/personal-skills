---
name: clear-tactful-writing
description: "Draft or revise Thai and English writing so the reader understands it on one reading and knows what to do: direct, fact-grounded, concise, natural, tactful, and free from corporate or AI-like phrasing. Use for emails, replies, follow-ups, requests, scheduling, boundary-setting, conflict handling, professional chat, status updates, requirement clarification, instructions, questions, Azure DevOps or work-item comments, and other practical messages."
---

# Clear Tactful Writing

Write so the reader understands on one reading and knows the next decision or action. Preserve the intended substance; adjust the social impact to suit the recipient.

## Core voice

- Be direct without sounding careless or confrontational.
- Provide only the context needed to understand the request.
- Prefer facts, constraints, and practical consequences over persuasive decoration.
- State what is meant and, when ambiguity carries risk, what is not meant.
- Use short paragraphs with one function each.
- Keep warmth restrained and genuine. Do not overpraise, oversell, or manufacture enthusiasm.
- Avoid vague, generic, over-poetic, over-designed, robotic, and excessively corporate language.
- Never invent interest, experience, reasons, availability, agreement, or commitments. This includes speed or timing the user did not state, such as `ทันที`, `เร็วที่สุด` or `right away`.
- Correct grammar and typing artefacts without making the result sound unlike Takoon.

## Choose the register

### Close working chat

Lead with the issue. Say what is unclear or ineffective, why it matters, and the expected correction. Keep it compact. A direct correction is acceptable; remove unnecessary sting.

Suggested movement:

`problem -> concrete reason -> required direction`

### Thai professional writing

Use natural, contemporary Thai with polite particles such as `ครับ`. Put the particle at the end of a complete sentence, outside any parenthesis, label or list item. Add tact through phrasing such as `ขออนุญาต`, `ถ้าสะดวก`, or `ไม่เป็นไรครับ` only where it performs a real social function.

Suggested movement:

`exact request, question or boundary (a short greeting may lead into the same sentence) -> context the reader needs -> reason or consequence -> practical next step -> concise thanks`

Do not bury the request under repeated apologies or ceremonial language.

### Work-item comments (Azure DevOps)

A work-item comment is a record on a shared ticket, not a letter. Read the ticket's full discussion first, so you do not ask what someone already answered.

- No greeting, subject line, or sign-off. Write as the user, or drop the subject; name only real people or roles.
- Once work has started, the comment states what you are doing. It does not ask permission. Use `Note: implementing with this understanding.` followed by numbered points, in English unless asked otherwise. That prefix is only for your own implementation notes: a request or handoff to someone else, in English or Thai, opens directly with the status or the request.
- To clarify requirements, ask only what the code, ticket, or spec cannot settle, and only what would change in-scope code or tests. State each item as the default you will build, so the reader confirms or corrects it instead of answering an open question.
- A reply that declines a fix, disputes a report or says no change is needed links something the reader can open: a failing-before and passing-after test log, a screenshot or a code line, plus the follow-up ticket when the cause lies elsewhere. Restating the conclusion is a claim, not proof.
- @mention someone only when the comment needs their action.

### English professional writing

Use plain international English: professional, warm, and restrained. Prefer simple sentences and ordinary words over corporate jargon. Use `Hi <name>` or a context-appropriate formal opening, and normally close with `Best regards`. When the notes give no name, skip the greeting or use a plain `Hi`, not a placeholder such as `Hi [Name]`. Never carry a Thai honorific such as `P'`, `พี่` or `Khun` into English, and never greet someone by their job title, as in `Hi Manager`.

Suggested movement:

`brief acknowledgement -> fact/context -> clear request or decision -> next step -> simple close`

Do not preserve non-native grammatical errors merely to imitate the source voice.

### Formal or high-risk writing

Prioritise scope control. Identify the exact statement, distinguish included from excluded meaning, state the requested action, and preserve a factual record. Remain calm and non-accusatory.

Suggested movement:

`reference -> clarification -> this means -> this does not mean -> requested action -> close`

## Drafting workflow

1. Identify the recipient, relationship, purpose, desired outcome, and risk of misinterpretation.
2. Separate confirmed facts from assumptions. Ask only if a missing fact materially changes the message; otherwise omit it. Use a neutral placeholder only for a fact the message cannot work without, never for a name in a greeting.
3. Write the substantive sentence first: the request, decision, boundary, correction, or update.
4. Add only the context necessary to make that sentence fair and intelligible. Test each fact from the notes: keep it only if the reader would answer, act, check or attach differently without it. Drop side details even when they share a sentence with a needed fact: where an example came from once the message states the example, cosmetic changes such as colours, fonts or pictures, past moves or renames, and team news. Keep any file, sheet, tab, folder or location the reader must open, fill in, compare against or attach to.
5. Add tact proportionate to the relationship. Do not weaken the substantive sentence.
6. Make the next action explicit when one exists. In ordered steps, put each check before the step that depends on it. Put what to do if a step fails directly after that step, before the steps that follow success. For example, in English: `2. Pay at the counter` → `3. If the card is declined, stop and call me` → `4. Once paid, take the form to room 3`. In Thai: `2. จ่ายเงินที่เคาน์เตอร์` → `3. ถ้าบัตรไม่ผ่าน ให้หยุดแล้วโทรแจ้งก่อน` → `4. จ่ายแล้วให้นำแบบฟอร์มไปที่ห้อง 3`.
7. Remove repetition, filler, artificial warmth, and claims the user did not make. Ask a question once: when the first sentence already asks it, end on the supporting facts, with no closing repeat such as `Please confirm which one to use`, `Let me know your decision`, `รบกวนยืนยัน` or `รบกวนตัดสินใจ`.
8. Check whether a reasonable recipient could interpret the message more broadly than intended. Narrow the wording if so.

## Editing an existing draft

- Preserve the user's real position and factual claims.
- Diagnose what feels wrong: vague, robotic, too blunt, too apologetic, over-formal, or strategically weak.
- Change the smallest amount needed to fix the problem.
- When tact is requested, soften the transition or framing, not the underlying truth.
- When brevity is requested, retain the decision, constraint, and next step before cutting anything else.

## Quality gate

Before returning a draft, verify:

- the purpose is clear on one reading;
- the actual request or decision is visible;
- no fact, motive, enthusiasm, or commitment was invented; reread every promise of what someone will do next and delete any speed word such as `right away`, `ASAP` or `ทันที` that the notes do not contain;
- politeness does not create ambiguity;
- directness does not sound needlessly hostile;
- each paragraph has one job;
- Thai sounds natural rather than ceremonial;
- English sounds clean rather than corporate;
- the ending gives an appropriate next step or closes cleanly;
- a message meant to be sent as-is has no bracketed placeholder such as `[Name]` or `[date]`.

Return one polished draft by default. Explain choices or provide variants only when requested or when a meaningful strategic trade-off exists.
