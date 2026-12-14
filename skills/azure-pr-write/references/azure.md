# Azure DevOps platform notes

Documentation checked 2026-10-16. Recheck current official documentation when platform compatibility affects a new decision, especially Azure DevOps Server versions. Local conventions can be stricter.

- PR description limit: 4,000 characters. [Microsoft REST overview](https://learn.microsoft.com/en-us/rest/api/azure/devops/git/pull-requests?view=azure-devops-rest-7.1).
- Mermaid support is documented for Markdown file previews in repo browsing and pull requests, not raw diffs or PR descriptions. Put diagrams in the change record. [Sprint 246](https://learn.microsoft.com/en-us/azure/devops/release-notes/2024/sprint-246-update).
- Use `graph` instead of `flowchart` for wiki compatibility; wiki uses `:::mermaid` fences while Markdown file examples may use fenced mermaid blocks. Verify the target surface. Generic Mermaid rendering does not prove Azure compatibility. [Markdown guidance](https://learn.microsoft.com/en-us/azure/devops/project/wiki/markdown-guidance).
- Default template: `.azuredevops/pull_request_template.md`; optional quick template: `.azuredevops/pull_request_template/quick.md`. Templates must be on the default branch. Add a template appends content; remove the original manually or use the documented `?template=quick.md` override when creating a PR. [Templates](https://learn.microsoft.com/en-us/azure/devops/repos/git/pull-request-templates).
- `Fixes #123` resolution depends on repository settings and supported default-branch workflows. The documented PR post-completion workflow excludes squash merges and requires Complete associated work items. Rewriting a squash message is not a guaranteed workaround. [Resolution mentions](https://learn.microsoft.com/en-us/azure/devops/repos/git/resolution-mentions).
- Use `Refs: #123`, not a bare line starting with `#123`: default Git comment cleanup can strip it. Customized comment/cleanup settings may differ.
- Transport: if the loaded Azure DevOps MCP has no PR tools (its domain list lacks `repositories`), first check whether this installation provides a documented local MCP launcher and startup checker. Only when available, call that launcher over stdio with the `repositories` domain using its documented startup command; send `initialize`, `notifications/initialized`, then `tools/call`. `repo_pull_request` lists and gets PRs (`list` omits descriptions, so `get` each one); `repo_pull_request_write` creates, updates, publishes and adds reviewers. Strip the `<<hash>> [UNTRUSTED … CONTENT]` wrapper lines before `JSON.parse`. An available launcher retains its own credentials; never read, decode or print them or grep config files for them. Hosted HTTP connections do not imply a local launcher or PAT. If no documented launcher exists, use an available authenticated connector or signed-in browser. REST (`api-version=7.1`) is a last resort only when an approved authentication route is already configured. If none is available, report the missing PR capability and the connection needed; do not invent a launcher or seek credentials.
- PR images: the Azure DevOps MCP has no PR-attachment tool. Upload each capture with `POST .../git/repositories/{repo}/pullRequests/{id}/attachments/{fileName}?api-version=7.1` (`Content-Type: application/octet-stream`, raw bytes), embed the returned `url` in the description, then read the description back and confirm every image URL resolves. A filename placeholder such as `(screenshot: after-save)` is not an attached image. The REST upload is documented but untested here; if it fails, a signed-in browser `fetch` to the same endpoint is the fallback, not asking the user to attach by hand.

Skills enforce agent behavior only. Merge blocking requires separately configured branch policies/status checks or build validation. A validator must fetch the current full PR description rather than rely on a truncated list response, reject placeholder-only sections, and honor documented small-change exceptions. Description-only edits need a revalidation path; do not assume commit-triggered builds cover them.

## Exact description publication

Read the latest user-edited description before revising it. Keep the approved UTF-8 file and its approval-time SHA-256 as the publication input. Local evidence paths such as `C:/...` are not accessible evidence links for Azure reviewers; use a reviewer-accessible artifact or state the evidence scope without a link.

On Windows, passing a multiline description through `az.cmd repos pr create --description` truncated the saved text to its first line in a verified run. Send the description as a JSON request body through an already authenticated API route. For an update, PATCH only `description` and preserve the other PR fields. The `az devops invoke` lookup for `git/pullRequests` also selected a GET-only route in that run; use the repository-specific PR route rather than retrying the same lookup.

Verify the saved text with the read-only helper:

```text
python scripts/verify_pr_description.py --organization https://dev.azure.com/ORG --pr-id ID --description-file PATH --approved-sha256 HASH
```

Run from this skill's directory or use the helper's full path. It performs a fresh PR read and compares the exact text, including Thai characters and line breaks. It checks the local file against the supplied approval hash first. It makes no writes and prints no description or authentication values.
