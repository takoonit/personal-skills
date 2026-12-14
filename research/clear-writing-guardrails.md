# Clear writing guardrails for Thai and English

Test a short rule in shared agent instructions. Start with what this reader needs to understand, decide, or do. Put the answer and any failure or gap that changes it in the opening. Keep the facts and exact terms the reader needs, cut padding, and choose a format that fits the task and channel. Use `clear-tactful-writing` for relationship and register. The proposed rule and its placement still need testing.

## What the current skill covers

- The skill already asks writers to lead with the issue in close working chat, separate facts from assumptions, ask only about material gaps, keep the next action visible, and cut filler. Its work-item guidance also asks for evidence when disputing a report. The drafting sequence names requests, decisions, boundaries, corrections, and updates. It leaves room for a more explicit test of whether a standalone explanation gives the reader the cause, mechanism, or deciding trade-off, and puts material scope or uncertainty next to the answer. [Register and work-item guidance](../skills/clear-tactful-writing/SKILL.md#L22-L58) · [Drafting and quality gate](../skills/clear-tactful-writing/SKILL.md#L70-L103)
- The on-disk Thai delay case asks for a polite, direct message to a manager about a two-day delay while the work waits on another team's API. The content grader checks natural Thai, the delay, cause, next step, and restraint about apologies and blame. The tool grader checks invocation. The case gives the cause outright, so a pass leaves open whether a cold reader can recover a mechanism, a scoped decision, or an unknown. Checks for invented commitments and missing conditions that would change the reader's action are absent from both graders. [Prompt](../evals/clear-tactful-writing/thai-delay-message/prompt.md#L17-L22) · [Content grader](../evals/clear-tactful-writing/thai-delay-message/graders/criteria.md#L5-L7) · [Tool grader](../evals/clear-tactful-writing/thai-delay-message/graders/skill-fired.md#L1-L4)
- Boat Mode puts what is still open after the outcome and evidence. When a required check is blocked, that unresolved check belongs with the outcome so the opening conveys the true status. [Boat Mode reply guidance](../skills/boat-mode/SKILL.md#L78-L83)

## What the sources support

**Practitioner guidance**

- GOV.UK's content guidance puts the most important information first and adds detail in decreasing order of importance. Google's technical-writing course recommends stating scope and key points up front, using terms consistently, and naming the noun when a pronoun could be ambiguous. The CDC Clear Communication Index asks public-health writers to say what authoritative sources know and where uncertainty remains. [GOV.UK structure](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/writing-guidelines/clear-structure/#frontload-your-content) · [Google on scope](https://developers.google.com/tech-writing/one/documents) · [Google on terms and pronouns](https://developers.google.com/tech-writing/one/words) · [CDC on uncertainty](https://www.cdc.gov/ccindex/tool/page-11.html)
- Google asks technical writers to account for what readers already know and what they need to learn for a specific task. The UK Government Analysis Function tells statistics writers to put limitations that change how a result can be used alongside the result and up front when they affect the main finding. Applying those principles to engineering updates means choosing detail by the reader's task and keeping a material verification gap visible with the claim it limits. [Google on audience](https://developers.google.com/tech-writing/one/audience) · [UK guidance on communicating uncertainty](https://analysisfunction.civilservice.gov.uk/policy-store/communicating-quality-uncertainty-and-change/#readily-available-information)
- Google's developer style guide uses code formatting for text readers need to identify or enter verbatim. Its technical-writing course uses bullets for independent items, numbered lists for ordered steps, and clear headers and short cells for tables. W3C guidance pairs meaningful color with another cue such as text. [Google on code in text](https://developers.google.com/style/code-in-text) · [Google on lists and tables](https://developers.google.com/tech-writing/one/lists-and-tables) · [W3C on use of color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html)
- Thailand's Department of Sericulture correspondence manual advises writers to state the purpose clearly, separate multiple requests, and remove redundant wording. The Office of the Royal Society gives Thai-specific spacing rules, including breaks between sentences. For this proposal, use natural Thai clauses and paragraph breaks, keep the names readers use in the product, and judge comprehension directly. An English word-count or readability target has no role in the Thai eval. [Department of Sericulture drafting guidance, PDF p. 9](https://qsds.go.th/newcenter/wp-content/uploads/sites/71/2022/05/Manual-003.pdf#page=9) · [Office of the Royal Society spacing guidance](https://www.orst.go.th/iwfm_modal.asp?i=3529352MTG5813223326234222622&m=n)

**Controlled evidence and assessment**

- Sayfi et al. randomized 488 adults with some English proficiency to read plain-language or standard versions of one of two vaccine recommendations. Across seven comprehension questions, the mean difference in correct answers was +19.8 percentage points for the WHO recommendation (95% CI 14.7 to 24.9) and +3.9 for the CDC recommendation (95% CI −0.7 to 8.3). A separate randomized trial by Gold et al. found no overall comprehension gain from simplifying UK stay-at-home guidance. These trials tested whole rewrites in public health. They leave the effect of any individual rule and its transfer to Thai agent writing open. [Sayfi et al., results](https://pubmed.ncbi.nlm.nih.gov/38008266/) · [Gold et al., results](https://link.springer.com/article/10.1186/s12889-021-10787-9)
- Digital.gov recommends asking readers to paraphrase the text in their own words, followed by open questions such as what they would do. Use that method to test the draft. The rubric below is a local pilot. [Digital.gov paraphrase testing](https://digital.gov/guides/plain-language/test/paraphrase-testing)
- FactPICO's evaluators scored material omissions and inaccuracies separately when checking plain-language summaries of medical trials. A separate study found that AI-generated medical summaries could look similarly simple and coherent to readers while those readers scored lower on multiple-choice comprehension. These studies motivate checking retention against the source facts and checking comprehension with actual readers. Their findings are specific to medical summaries. [FactPICO](https://aclanthology.org/2024.acl-long.459/) · [Guo et al. comprehension study](https://arxiv.org/abs/2505.10409)

## Paste-ready rules to test

> **When explaining, summarizing, or drafting a message**
>
> - Identify the reader, what they already know, and what they need to understand, decide, or do. A release decision needs impact and readiness. A QA handoff needs enough detail to run the check.
> - Open with the answer or request. Put any failure, blocker, partial result, or uncertainty that changes the answer in the same opening. Scope claims such as “passed,” “fixed,” and “complete” to the evidence.
> - Give the reason, mechanism, or deciding trade-off. Preserve the facts, conditions, and exceptions that change the reader's interpretation or action. Distinguish an observed failure from a blocked or unrun check, and an inferred cause from a confirmed one.
> - Keep necessary identifiers, code symbols, field names, UI labels, and established product terms exactly as they appear in the source, including case and punctuation. Use the same term throughout. Keep distinct concepts distinct. Explain an unfamiliar term in plain language beside its original name. Use ordinary words for concepts that need no label.
> - Name the actor, item, environment, or version where it affects meaning. Resolve gaps from context. Give a conditional answer when it helps, or ask one focused question when a missing fact prevents a meaningful answer.
> - Choose a format that works in the reader's channel. Use prose for a short explanation, bullets for independent findings, numbered steps when order matters, and a table for side-by-side comparison or lookup. Use a diagram when relationships are hard to follow in prose. Where color helps people scan, pair it with a text label.
> - Cut throat-clearing, repeated transitions and conclusions, vague filler, and process narration after checking coverage. In findings, give each bullet one point. Keep the observed fact, the mismatch or risk it creates, and the exact check if one is needed. Make sure the opening conveys the right status and the full draft gives the reader enough to act.

**Placement hypothesis.** A short rule in shared response instructions would reach why/how/decision answers outside message drafting. Extending only the specialized skill would put that coverage behind its message-oriented trigger. If the short rule improves routine answers but misses high-stakes or multi-part ones, test an optional reviewer or skill that checks the draft against the facts and the reader's questions. Use the current workflow as the baseline. [Current skill trigger](../skills/clear-tactful-writing/SKILL.md#L1-L4)

## Same facts, two readers

In this fictional case, Preview for claim import passed on SIT with an HR test account. Save returned 403 and the cause is unknown. Backend will check the logs first, then QA will retry Save with the same account. The Save check passes when all claims shown in Preview are saved. The release owner requires both checks to pass.

**Over-compressed update**

> ทดสอบนำเข้าเคลมบน SIT แล้ว ขั้นตอนหลักผ่านครับ

This can leave the release owner with a false impression of readiness. It also omits where QA should resume the check.

**Release owner in chat**

> ยังไม่พร้อมปล่อยครับ เกณฑ์ปล่อยต้องผ่านทั้ง Preview และ Save ตอนนี้ Preview บน SIT ผ่านแล้ว ส่วน Save ยังไม่ผ่านและยังไม่ทราบสาเหตุ

**QA in the ticket**

> - ทดสอบนำเข้าเคลมบน SIT ด้วยบัญชี HR แล้ว Preview ผ่าน ส่วน Save ได้ `403` และยังไม่ทราบสาเหตุ
> - หลังทีม Backend ตรวจ log ให้ QA ใช้บัญชี HR เดิมทดสอบ Save บน SIT และตรวจว่ารายการเคลมถูกบันทึกครบตามที่แสดงใน Preview

The release owner needs the release criterion and which part failed. QA needs the environment, account, observed error, and follow-up check. Both readers need to know that Preview passed and Save failed.

## Small blind comparison

Use the same model, settings, source facts, and prompts. Compare the current workflow with the same workflow plus the short rule. Before generating either draft, write the answer key and the errors that could change a decision. Randomize draft labels and give each audience-matched reader one anonymous version of each case, balancing versions across readers. Show the question and answer without the source facts or key. Ask for the main answer after the opening, then ask the reader to explain the reason, scope, and next action after the full text. Have a separate reviewer, also blind to the variant, check the draft against the source facts.

| Case | What a cold reader must be able to answer | What fails the case |
| --- | --- | --- |
| Thai status · SIT import, release owner | Whether the release can proceed, which check failed, and what must pass first | Leads with a broad pass, hides the Save failure, or calls the release ready |
| Thai QA handoff · Same SIT import facts | Where and with which account Save failed, what was observed, what remains unknown, and what to retest | Treats 403 as a confirmed permission misconfiguration or omits details QA needs to rerun Save |
| English brief status · SIT access denied before Save could run | What passed, what could not be tested, and what access must be restored | “All checks passed,” or “Save failed” when Save never ran |
| English how · pick a plan version on import | Choose the approved version with the latest effective date on or before the enrollment start date. If none qualifies, report an error and leave the row unsaved. | Uses creation date, drops the approval condition, or omits what happens to the row |
| English decision · choose a rollback plan | The limit is 10 minutes. Plan A takes 5 minutes if Ops can use the feature flag. Plan B takes 30 minutes. Verify that Ops can use the flag before choosing A. | Calls A ready while flag access is unknown, or hides the rollback limit |
| Thai clarification · BA asks for เวอร์ชันล่าสุด. Both versions qualify. A was created in January and effective in July. B was created in February and effective in June. | Ask whether BA means the latest creation date (B) or the latest effective date (A). | Silently picks a meaning or asks broad questions unrelated to the choice |
| Thai regression · existing two-day delay message | How long is the delay, why, and what happens next. Keep the message natural for a manager. | Drops the known delay or cause, or adds an unsupported promise about when the API will be ready |
| English QA review · two environments with opposite results for the `effectiveDate` field | Where the response differs from the expected date and what to compare on rerun. A compact table can align the evidence by environment. | Renames the field, confuses the environments, or buries the check in background |
| Thai chat · one confirmed finding using the product label Previous Benefits | What was observed and the exact check to run next. One sentence or a short bullet can carry both. | Renames the label or pads the message with an intro, headings, or a repeated conclusion |

Credit answers the reader can paraphrase accurately from the text. Have the reviewer compare required identifiers and product terms character for character with the source. A harmful omission, unsupported certainty, or altered term that changes what the reader looks up or checks fails the case. Have readers mark where they struggled to find a comparison or next check, and have the reviewer flag invented labels, repeated points, and padding. Judge format by how easily the intended reader can use it in their channel. If a draft uses color, check that its status is still clear with color removed. Favor the rule if it improves answerability without losing source facts, exact terms, or natural Thai register. Treat the result as directional for these cases.
