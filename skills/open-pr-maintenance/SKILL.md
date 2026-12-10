---
name: open-pr-maintenance
description: Iterate an open-source pull request from its URL through review, revision, validation, and authorized updates. Use to address feedback, prepare a PR for merge, or complete post-merge review and improve the workflow from observed results.
---

# Open PR Maintenance

## Overview

Use this skill to keep public PR work tidy and auditable. It covers the loop
from review intake through code changes, validation, public evidence updates,
maintainer replies, and post-merge retrospectives.

## Source

Source basis: public-safe workflow distillation from open-source PR maintenance
practice. This skill is not tied to a single upstream file yet. When archiving a
concrete PR, add the public PR, review comment, CI/check, and discussion links
in `materials/prs/<topic>/README.md`.

## Workflow

1. Resolve the supplied PR URL to its upstream repository and PR number.
   Read the current head, base, diff, CI, and maintainer feedback. Use the
   target repository's contribution rules. If a local workbench skill is
   available, use it to find the matching work item and resume its acceptance
   gates and prior evidence.
2. Classify comments as correctness, API behavior, tests, docs, style, or
   question-only.
3. Audit the current branch against the latest public base before changing it.
4. Make the smallest public-safe change that answers the review.
5. Run relevant tests or explain why they were not run. Before pushing the
   final candidate, inspect the target branch's PR-triggered CI workflows and
   run equivalent local checks where practical. Record the tested SHA,
   environment, commands, and results. Rerun affected checks after formatter
   changes, then verify remote checks for the same SHA.
6. Complete any required independent review on the current head. Update the
   evidence and prepare a concise reply or PR description as needed. Publish
   those updates when authorized. Treat readiness for merge as the default
   endpoint. Merge only with explicit authorization.
7. Run the [workflow improvement checkpoint](references/review-loop.md#workflow-improvement-checkpoint)
   once at the requested delivery milestone. Use merge readiness by default.
   If the task includes merging, use the verified merge instead. Record progress
   and evidence at intermediate handoffs. When a tracked PR later merges, follow
   the [post-merge retrospective](references/review-loop.md#post-merge-retrospective)
   and carry forward the completed delivery checkpoint.

## Communication Rules

- Lead with facts and links to public evidence.
- Do not paste noisy logs; summarize the key failing or passing lines.
- Do not mention private branches, internal case IDs, private model paths, or
  local-only patches in public replies.
- If validation did not prove a speedup or correctness claim, say so directly.
- Avoid reopening resolved threads unless the new change materially affects
  that thread.

## References

- Use [review-loop.md](references/review-loop.md) for a compact PR maintenance
  checklist.
- Use [../../materials/templates/review-response.md](../../materials/templates/review-response.md)
  when archiving review replies.
