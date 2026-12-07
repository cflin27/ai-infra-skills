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
- Record commands, exit status, and important output.
- Keep private logs out of public artifacts.

## Reply

Use this shape:

1. Acknowledge the review point.
2. State the change or reason no change was needed.
3. State validation.
4. Mention remaining limitations only if they matter to merge safety.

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
- For public archival, retain only public-safe material and use the approved
  publication workflow.

A distilled public record can include:

- PR link and public base commit.
- Design summary or RFC sketch.
- Validation and benefit summary.
- Review comments addressed.
- Links to public commits, checks, and discussion.
