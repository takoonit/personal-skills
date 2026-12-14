---
name: thai-ticket-summary
description: Summarize a defect ticket or rewrite investigation findings in Takoon's natural Thai working voice using Found, Problem, Cause, Solution. Use for concise ticket summaries and business-facing explanations of a bug and its proposed fix.
---

# Thai ticket summary

Turn supplied ticket details, investigation findings, or an existing draft into one ready-to-paste Thai summary. This is a writing task. Do not resume implementation, repeat an investigation, or publish to a tracker unless asked.

## Read the available context

- Use the current conversation and supplied findings before requesting more information.
- Carry forward the user's wording corrections and scope decisions.
- If a main thread is explicitly provided, read its relevant messages with the available thread tool. Do not change its files or take over its task.
- Preserve the difference between reported behavior, verified findings, and a proposed solution. Do not turn source inspection into a claim of deployed verification.
- If the cause is unknown, say it is still unconfirmed. Do not infer it from the symptom or invent a fix. Ask only when missing information prevents a useful summary.

## Write four paragraphs in this order

Use these exact English labels, each followed by Thai prose. Keep the labels even when general prose guidance discourages inline headings. Follow a different format if the user explicitly requests one.

**Found:** State what happens in business terms. Name the screen or action, what appears or fails, and the expected outcome. A business reader should understand this paragraph without knowing the implementation.

**Problem:** Explain when the issue occurs and which cases it affects. Add the trigger or scope instead of repeating Found. Keep internal symbols out unless they help explain the condition.

**Cause:** Explain the mechanism supported by the available evidence. Keep a relevant component or field name when it makes the cause clear. If discussing an earlier fix, distinguish a newly introduced defect from an existing defect that became visible. Include that history only when relevant and supported.

**Solution:** State the smallest proposed correction, any behavior that must remain intact, and the meaningful regression coverage. Describe it as proposed unless implementation is confirmed. Mention excluded systems or tickets only when needed to prevent a likely scope misunderstanding.

## Match the voice

- Write natural contemporary Thai as a concise working chat, not a literal English translation or a formal letter.
- Preserve proper nouns, product names, UI labels, technical identifiers, IDs, and code values exactly. Keep familiar terms such as Make correction, Insert, dropdown, Rule, Save, and regression tests when they match the source. Do not force English terms into an otherwise clear Thai sentence.
- Omit personal names, QA, reporter, developer, and other role attributions unless the person's identity or responsibility changes the solution or required action. Write what the system does instead of who noticed it.
- Keep one short paragraph per label, usually one or two sentences. Use `ครับ` sparingly when it fits the user's voice.
- No greeting, sign-off, writing commentary, praise, or offer to continue. Return one polished draft.
- Do not add unrequested estimates, owners, commitments, investigations, or approval steps.
- Preserve material uncertainty and scope limits. Do not add broad claims such as “Backend has no issue” without evidence.

## Example

Illustrative wording when the supplied findings establish the behavior and cause below.

**Found:** ตอนเปิด Make correction หรือ Insert ระบบแสดง Benefit Plan ID พร้อมเลข version เช่น `UAT_MED_001-04` ซึ่งควรแสดงเป็น Group `UAT_MED_001` เหมือนหน้าอื่นครับ

**Problem:** ถ้า version ที่ Rule ใช้อยู่ไม่มีใน dropdown ช่อง Benefit Plan ID จะแสดง version ID แทน Group เคสนี้เกิดกับ version เก่าได้เหมือนกัน

**Cause:** fallback label ยังใช้ version ID ทั้งที่มี `plan_group` อยู่แล้ว

**Solution:** ใช้ `plan_group` เป็น fallback label โดยค่าที่ส่งตอน Save ยังเป็น version ID เดิม เพิ่ม regression tests ให้ครอบคลุม version เก่าและอนาคต กรณีไม่มี `plan_group` และตรวจว่าค่า Save ไม่เปลี่ยน

Use the example's structure and voice, not its diagnosis. Never copy its fields, behavior, or proposed fix into an unrelated ticket.

## Check before returning

- Found describes the observed business outcome and expected result.
- Problem adds the trigger or affected cases rather than duplicating Found.
- Cause states only what the supplied evidence supports.
- Solution preserves required behavior and does not claim unfinished work is done.
- Proper nouns and identifiers retain their original spelling.
- People appear only when they affect the solution or required action.
- The output contains the four requested paragraphs and no unnecessary preface.
