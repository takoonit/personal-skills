---
name: qa-progress-report
description: "Write or validate a QA progress report (RTM) as HTML with a four-column table. Use for \"report back to QA\", \"QA progress report\", \"RTM\", \"แจ้ง QA\", \"post QA progress\", \"WI discussion from qa-*.html\", \"validate qa-*.html before WI post\", or /qa-progress-report after meaningful progress (DEV proof, PR, or SIT). Also use when another skill is about to post an existing qa-*.html to a Work Item. Do not wait for SIT."
---

# QA progress report

Write one Teams-ready message in the layout below. Draft only unless a sibling skill (for example [`work-item-promote`](../work-item-promote/SKILL.md)) is posting after the operator approved the exact content. Never invent consent to post, and never copy to the clipboard unless the user asks.

When asked to post or when a sibling is about to post an existing `qa-*.html`, validate it against this skill's table contract first and fix the draft files before any Work Item write.

## Gather from the work already done

Take every value from this session, the WI, the PR and any deploy. Do not rerun tests or investigate again. When the user only owns the paste destination (for example an already-open Teams group), gather WI, PR and deploy facts yourself from the tracker and forge; do not ask them to re-supply those facts.

- **WI id.** The ticket being reported. Check it against the ticket you fixed; never copy an id from an old example.
- **Requirement.** One short Thai scan-line with the same meaning as the WI. Keep product nouns from the WI title/AC and code (for example Benefit Plan ID, Lineage). Shorten the grammar around those terms; do not invent nicknames or metaphors, and do not pack every scenario into denser prose — leave cases to the table rows.
- **Progress line.** State what is true now (fixed and verified on DEV, PR open, on SIT, etc.). Do not invent a SIT deploy. Do not stop the report when SIT is pending; this skill is a progress update.
- **Test header.** Result is `Passed` only when every row passed, otherwise `Failed`. By is the user's first name. Date is the day the tests ran, as `18 Nov 26`. Env is the environment the tests actually ran on, with the test employee and why that employee fits, e.g. `DEV (พนักงาน 20800055, Future hire)`. Never write SIT for a DEV run.
- **Rows.** One row per use case you checked on a real screen, usually one per Proof of Works step. Test Steps say how you tested it, so QA can repeat it: role, menu path, action, and what you checked. For a **fresh** draft, a short `→` chain is fine as a ceiling. When **reshaping** existing Proof cells into the table, keep distinct actions as separate lines (`<br>` in HTML); do not collapse already-correct multi-line steps into one arrow chain. Expected Result restates the requirement for that screen. Actual Result is `Pass` or `Fail` from what you saw. Leave out cases you did not check, and keep Fail rows.

## Build the message

Teams does not render Markdown tables, but it keeps a pasted HTML table. Write two UTF-8 files in the scratchpad (or `.audit/` when the session shares a checkout).

`qa-<id>.html` is the rich message:

```html
<p><progress line in Thai>  WI <id></p>
<p><requirement, short Thai restatement></p>
<p><b>Test Result:</b> <Passed|Failed> <b>Test By:</b> <name> <b>Test Date:</b> <d Mon yy> <b>Test Env:</b> <env (test data)></p>
<table border="1" cellpadding="4" style="border-collapse:collapse">
<tr><th>Use Case Area</th><th>Test Steps</th><th>Expected Result</th><th>Actual Result</th></tr>
<tr><td><condition> → <screen></td><td><role><br><menu path><br><action><br><what you checked></td><td><what the screen shows or hides></td><td><Pass|Fail></td></tr>
</table>
```

`qa-<id>.txt` is the same message as plain text, with the table as tab-separated lines, for apps that drop HTML.

Keep the first two lines in Thai. Write the table in English, with screen names as the UI labels them. Escape `<`, `>` and `&` in values inside the HTML. Keep the report short: few rows.

**Clear, not verbose.** Same bar for the requirement line and the table: short phrases QA can scan, same meaning as the WI. Prefer plain wording for connectors and filler, but keep WI/product terms; do not invent shorthand and do not write unexplained abbreviations such as "AC". One short phrase per idea is enough.

Copy to the clipboard only when the user asks (`SKILL_DIR` is this skill's install directory):

```powershell
powershell.exe -NoProfile -STA -ExecutionPolicy Bypass -File "$SKILL_DIR/scripts/copy-teams.ps1" -HtmlPath <qa-id.html> -TextPath <qa-id.txt>
```

## Example (WI 78674)

```html
<p>แก้ไขแล้ว ตรวจบน DEV แล้วครับ  WI 78674</p>
<p>พนักงานที่ไม่มีการ Submit Terminate ไม่ควรแสดง Section terminate และ error "Unable to load termination dates."</p>
<p><b>Test Result:</b> Passed <b>Test By:</b> Takoon <b>Test Date:</b> 18 Nov 26 <b>Test Env:</b> DEV (พนักงาน 20800055, Future hire)</p>
<table border="1" cellpadding="4" style="border-collapse:collapse">
<tr><th>Use Case Area</th><th>Test Steps</th><th>Expected Result</th><th>Actual Result</th></tr>
<tr><td>Future Hire without submitted termination → Create Special Benefit</td><td>Log in as HR Admin → Benefit → search 20800055 → Create Special Benefit → open the form and check for the Termination section and errors</td><td>Termination section is not displayed, and no error is shown.</td><td>Pass</td></tr>
</table>
```

## Hand off

Show the message in the reply as a Markdown table preview and give both file paths. Say the HTML is Teams-ready (paste with Ctrl+V when they want). Do not copy to the clipboard unless asked. Then list in one line each: rows left out and why, and anything the Env line does not cover.

When validating an existing `qa-*.html` before a Work Item post: confirm the four-column `<table>` is present, requirement line keeps product nouns, and multi-step cells keep line breaks. Fix the draft files first; posting is owned by the caller after exact-content approval.
