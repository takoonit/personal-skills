---
name: work-item-promote
description: "Promote a merged Work Item fix to the next environment and close the loop. Use for \"promote to SIT\", \"cherry-pick to sit\", \"full develop→sit release\", \"merge develop into sit\", \"release develop to SIT\", \"if CI passes, merge and promote\", \"inform QA when SIT is online\" or \"move the ticket\". Runs the repository's release order, waits on the deploy stage, then updates the Work Item and QA."
---

# Work Item promote

Promotion is the release order after the source PR is approved: source PR merged, environment branch updated, deploy confirmed, tracker and QA told. Run it inside the [chain](../work-item-delivery/SKILL.md) or on its own; it needs no delivery run, only the PR and Work Item ids.

## Release facts

Read the repository's release facts before acting: the runtime `config.json` `release` block when present, else project memory, else ask once and save the answer to project memory. A release fact is:

- **source branch** the PR targets first (for example `develop`) and **environment branch** promoted to (for example `sit`);
- **promotion method** how the environment branch receives the change: **cherry-pick** the fix commits onto a branch cut from the environment, or **full source→environment merge** (for example merge `develop` into `sit`). When the user names a method, that wording wins over the skill default or a remembered default; restating "cherry-pick" or "full release" mid-chain overrides the earlier choice for the remaining steps;
- **promotion branch name** cut from the environment branch when the method is cherry-pick (for example `<fix-branch>-on-sit`); unused for a full source→environment merge whose source is already the source branch;
- **merge strategy** for the environment PR, and whether its source branch is deleted (how the PR completes, not which topology feeds it);
- **deploy pipeline and stage** whose success means the environment is online;
- **CI gate**: the forge's required checks, or, when the forge runs none, a local verify on the exact head being merged;
- **PR conventions**: optional reviewers, attribution policy.

Keep organisation names, identities and URLs in config or memory, never in this skill.

## Steps

1. **Source PR merged.** Confirm the source PR is Completed and its merge commit is on the fetched source branch. Until it is, the environment branch stays untouched: promoting first leaves the source and environment branches mismatched. Merging the source PR follows [`work-item-approved-action`](../work-item-approved-action/SKILL.md).
2. **Gate.** Apply the CI gate to the merge commit. With no required forge checks, the gate is the repository's local verify on that commit; the green post-merge pipeline is a deploy signal, not the gate. A missing run is not a pass. When the user named a pre-promote verification (for example retest on DEV and promote only if it passes), that check is part of this Gate and is separate from forge CI and from the Online deploy stage.
3. **Update the environment branch.** Follow the **promotion method** release fact:
   - **Cherry-pick.** Cut the promotion branch from the fetched environment branch, cherry-pick the source PR's commits in order, and run the same local verify on the cherry-picked head, which no check has seen yet. A conflict stops here with the conflicting files.
   - **Full source→environment merge.** Open (or reuse) a PR whose source is the source branch and whose target is the environment branch (for example `develop` → `sit`). Do not cut an `-on-sit` cherry-pick branch for this method. Run the same local verify on the source tip being merged when the forge has no required checks.
4. **Environment PR.** Open it with the repository's PR conventions (unless step 3 already opened the full-merge PR), merge it with the configured strategy once the user's instruction covers merging, and read the result back from the forge.
5. **Online.** Watch the deploy pipeline triggered by the environment merge until the configured stage succeeds, and confirm it deployed the merged commit. That stage is the online signal. Reaching the environment's site directly is out of scope.
6. **Close the loop.** Move the Work Item to the state the team uses for "ready to test" and post the QA note. Show the exact content and get approval before posting, even inside a pre-authorised chain. Path approval of a named file is not approval of its body against the required layout.

   - **RTM / `qa-*.html`.** When the operator names an RTM or `qa-*.html`, validate it against [`qa-progress-report`](../qa-progress-report/SKILL.md) (four-column HTML `<table>`: Use Case / Steps / Expected / Actual) before any Work Item comment. Do not re-author that artifact as a minimal promote stub that leaves out test steps.
   - **Agent-written note (no RTM named).** State what changed, where to test and the deployed commit; leave out test steps unless asked.
   - **Post rich HTML.** Post full HTML via the Work Item Comments REST API with a UTF-8 JSON `{"text":…}` body. Do not use `az boards work-item update --discussion` for multi-line or HTML notes — it can report success while collapsing the body to a one-line stub. After every write, read back the latest comment and confirm length (and required shape such as `<table>` when posting an RTM) before claiming success.
   - **Mid-edit.** Once copy is under live revision, update draft files only. Each additional Work Item comment needs fresh exact-content approval; a format complaint is not consent to re-post.
   - **Monitor closeout.** Pause a schedule with `enabled: false`; do not delete it. Disable the schedule and claim Done only after structural acceptance of the published note, not merely System.State plus non-zero comment length.

   If more environment patches land after that ready-to-test transition, reopen or amend the QA note (with fresh approval) and read the Work Item state back before claiming the loop is still closed.

### Post-land: no history "repair"

Cherry-pick SHAs already on the environment branch are history that a later full source→environment merge cannot remove. If the user asks whether a full merge would fix redundant commits, explain that the duplication stays, do not open a remediation full-merge PR, and wait for an explicit new goal (for example sync remaining source-only commits, knowing history stays duplicated).

Done when the environment PR is Completed, the deploy stage is green for the merged commit, the Work Item state is read back, and the published QA note passes structural read-back (full body landed; RTM notes include the required `<table>`). Report each with its link.
