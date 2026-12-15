# Open PR Review Loop

## Intake

- Fetch latest PR metadata and review comments.
- Confirm the branch still targets the intended public base.
- Identify whether each comment requires code, tests, docs, or explanation.

## Public interface contract

- Map every affected entry point to intended behavior and actual execution.
  For a shared device option, check both CLI and service paths, device
  selection, execution, and explicit rejection where unsupported.
- Compare the shortest invocation, default, automatic and explicit routes,
  aliases and incompatible combinations. Follow naming conventions already
  published by the repository.
- Check help, examples, user docs and repository skills that teach that option.
- For independent reviews, provide the target revision, relevant call chain
  and validation scope. Reproduce reported failures before changing code.
- Track shared files across parallel PRs. After a sibling merges, refresh the
  base and verify the affected paths on the integrated revision.

## Revision

- Keep commits focused on the PR topic.
- Avoid carrying unrelated local edits.
- Prefer upstream project patterns over new abstractions.
- Update tests near the changed behavior.

## Validation

- Run the narrowest meaningful tests first.
- Add broader tests when the change touches shared behavior.
- Before pushing a final candidate, inspect all PR-triggered workflows in the
  target branch and run local equivalents for hooks, tests, build, and docs
  where practical. Rerun affected checks after formatter changes, record the
  tested SHA, then verify remote checks for the same SHA.
- For changes affecting inference execution or rendered output, include paired
  output from the same input and a representative pretrained checkpoint in the
  first review. Label tiny or random-weight runs as smoke evidence. Provide
  decoded comparisons and clickable originals for displayed media. For timing,
  label the measured interval, show each observed direction including
  regressions, and keep full CLI latency separate from the inference interval.
  Tie the claim to the tested SHA and sample scope. When requesting independent
  review of the PR description, record the reviewed body revision separately
  from the repository diff. [Cache-DiT #1499](https://github.com/vipshop/cache-dit/pull/1499)
- Record commands, exit status, and important output.
- Keep private logs out of public artifacts.

## Reply

Use this shape:

1. Acknowledge the review point.
2. State the change or reason no change was needed.
3. State validation.
4. Mention remaining limitations only if they matter to merge safety.

## Workflow improvement checkpoint

Run this once when the full requested PR iteration reaches its agreed endpoint.
For work toward merge readiness, the required changes, validation, and review
must be complete. If the agreed endpoint is a merge, review the workflow after
that merge is verified. During fixes, experiments, reviews, or waits, append
evidence and the next action to the existing work item.

- Identify any observed repeatable miss or bottleneck from the review, test,
  experiment, or execution record. State the earlier signal, the concrete
  check or change, and how the next task can verify it.
- Apply the smallest justified fix to an existing instruction, checklist, or
  script. Keep repository contracts and evidence with the project or local
  work item. Change the shared skill or lesson when the rule is reusable
  across repositories and supported by public evidence or a portable example.
  Record a pending hypothesis with its next check in the work item.
- Identify the actual installed skill checkout before editing it. Validate
  docs and links, or exercise changed scripts against the failure they address.
  Preserve unrelated edits and stage only this task's diff. Where publication
  is authorized, check the destination and staged content, push, then read
  back the remote revision. Otherwise record the local update and its location.
- Record the completed scope and final validated head in the work item, even
  when there is no supported change. Resume pending publication from that record.
  Repeat the checkpoint only when materially new feedback or scope leads to a
  newly completed iteration. Keep tracking an expected merge through the
  existing tracking mechanism when configured.

- When modifying a forward wrapper or an offload hook, exercise the full
  lifecycle on both the target base and the candidate. Install the hook, enable
  the feature, call forward, disable it, call forward again, then re-enable
  it. Assert which wrapper runs, the hook call counts and output parity at
  each stage. Record any pre-existing teardown failure and its scope.
  [Cache-DiT #1530 review](https://github.com/vipshop/cache-dit/pull/1530#pullrequestreview-6341701362)

## Post-merge retrospective

- Confirm the merge commit, final PR head, and exact validation revision. Keep
  historical measurements tied to their tested code.
- Read maintainer review, inline and conversation comments. Separate existing
  contracts that could have been checked earlier from newly expressed design
  preferences. Record the missed signal, what the team was optimizing for,
  and the earliest check that would have caught it.
- Measure the normal critical path from phase start/end records. Separate
  parallel work, resource waits and external incidents. Choose a small number
  of changes and define what to measure on the next contribution.
- Update the owning repository for project behavior, the user's local tools
  for environment preferences, and existing shared skills for reusable
  methods. Reconcile run ownership and any task-specific polling before closing.
- Record the platform merger if applicable. Use upstream repository, PR
  number, and merge SHA to avoid repeating a completed retrospective.
  If a delivery checkpoint already covers this work, append the merge facts,
  subsequent maintainer feedback, and any new evidence to the same record.
  Apply only new lessons through the
  [workflow improvement checkpoint](#workflow-improvement-checkpoint).
  Resume any pending publication from the existing record. Retain only
  public-safe material in public archives.

A distilled public record can include:

- PR link and public base commit.
- Design summary or RFC sketch.
- Validation and benefit summary.
- Review comments addressed.
- Links to public commits, checks, and discussion.
