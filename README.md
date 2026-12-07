# AI Infra Skills

Open archive for reusable agent skills and public contribution materials.

Start with [AGENTS.md](AGENTS.md). It is the stable human entry point for this
repository and links to the detailed skills and material templates.

## Local use

Keep a single checkout and link the skill directories you use under
`~/.agents/skills/` for Codex. Link each whole directory so references and
scripts travel with its `SKILL.md`. With a sparse checkout, materialize the
selected directories first. Open a new session and verify that the skills
appear before relying on them.

Use `open-pr-maintenance` for review and post-merge follow-up. Add
`performance-experiment-lifecycle` and `source-identity-audit` when a change
needs runtime or performance evidence. Supply project acceptance criteria
and fixtures through the task context.

## Iterate a PR from its URL

> Use `$open-pr-maintenance` to iterate this PR: `<PR URL>`.

The skill resolves the PR, applies project acceptance gates, and works toward
merge readiness. Each execution round includes a workflow improvement checkpoint.
When a tracked merge is confirmed, the skill also completes the retrospective.

## Updates

Use the [maintenance checklist](AGENTS.md#maintenance-checklist) to promote
an observed, reusable lesson into the existing skill or lesson. Keep public
examples reproducible with public inputs. Record the skill revision alongside
the tested source revision when either matters to reproduction.
