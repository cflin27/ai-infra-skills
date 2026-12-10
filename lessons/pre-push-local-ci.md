# Run the PR's CI locally before publishing

Before pushing a final candidate, inspect the target branch's GitHub Actions workflows and reproduce each PR-triggered check locally where practical. Cover repository hooks, the workflow's actual CPU test files and installation/import checks, documentation builds, and package builds. Use the configured CI Python version and dependencies where possible.

Run formatters before the final validation pass. If a hook modifies files or any source changes afterward, rerun affected checks against the exact candidate SHA. Record that SHA, environment, commands, and results. After pushing, verify GitHub checks for the same SHA. State any platform-only check that still needs the remote run.

`vipshop/cache-dit#1494` is a concrete example. GitHub pre-commit failed because YAPF reformatted a CLI help argument. The same hook fixed it locally. On the final PR HEAD, local pre-commit, the four CPU workflow test files (37 tests), strict MkDocs, and wheel build passed, followed by all four GitHub workflows. See the [workflow run](https://github.com/vipshop/cache-dit/actions/runs/48327912598/attempts/2) and [PR checks](https://github.com/vipshop/cache-dit/pull/1494/checks).

Track the number of actionable, locally reproducible failures first found by remote CI after the local gate is adopted. The next-contribution target is zero.

[Cache-DiT #1499](https://github.com/vipshop/cache-dit/pull/1499/checks) was the next contribution using this gate. All four GitHub workflows passed on its final candidate with zero locally reproducible failures first found by remote CI. Keep tracking this count on subsequent contributions.
