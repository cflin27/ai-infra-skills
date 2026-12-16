# Public Archive Checklist

## Required

- README explains the public purpose and conclusion.
- Manifest indexes all public files.
- Config records public source, model/workload, input, and runtime identity.
- Reproduce notes distinguish executed commands from templates.
- Validation summary states timing, correctness, profile, and limitations.
- Code index links to public commits, PRs, or source files.
- Local artifacts are listed separately and not committed.

## Safety Scan

- No credentials or tokens.
- No private hostnames or absolute private paths.
- No private prompts, datasets, media, or checkpoints.
- No raw logs with full environment dumps.
- No unpublished source patches.
- Inspect embedded metadata in generated media as well as companion text files.
  Save the original privately when metadata needs removal. Confirm that the
  sanitized image decodes to the same RGB pixels before publishing and label
  the artifact accordingly. [Cache-DiT #1542](https://github.com/vipshop/cache-dit/pull/1542)

## Consistency

- Units are explicit.
- Warmup, formal timing, profile, and correctness modes are separated.
- Missing evidence is marked as not run or unavailable.
- Links and relative paths resolve.

## Preparing the Evidence Commit

- Reuse a verified evidence checkout or sparse worktree. Check the remote owner,
  repository and destination ref before writing, especially when a fork and
  upstream use the same branch name.
- Start with the smallest reviewable evidence bundle: exact commands, results
  table, machine-readable metrics, and representative paired outputs.
- Stage the reviewed files together. Link to paths at an immutable public
  commit, and verify the final links from the PR description. Keep bulk trace
  transfers separate from the small bundle when the review can proceed with
  summarized evidence.
