# Ascend Profile Evidence Checklist

Use this checklist before trusting a profile comparison.

## Run Identity

- Public repository URL, branch, and commit are recorded.
- Baseline and candidate are built from the same public base except for the
  tested change.
- Model, tokenizer/processor, public input, seed, output shape, steps, batch,
  and parallelism are recorded.
- Device type, driver/CANN/runtime versions, framework versions, and profiler
  settings are recorded.

## Timing Integrity

- Warmup runs are listed separately and excluded from formal means.
- Formal timing is profiler-disabled and repeated enough for the claim.
- Profile runs are separate from formal timing.
- Per-rank distributed stage times use a stated rule, such as per-request
  maximum across ranks, before averaging requests.
- Units are checked for every CSV or profiler table.

## Profile Completeness

- Trace view, kernel table, operator statistics, and step summary exist.
- The profile time range matches the intended request and stage.
- The raw dump was exported or analyzed by a supported offline method.
- The report states whether stacks were collected.

## Comparison Hazards

- Allocator state was reset or the limitation is documented.
- Device group occupancy was checked before each run.
- Baseline and candidate were not run through different service pipelines.
- Exactness, numeric tolerance, or media equivalence was checked when behavior
  might change.

## Transfer and Triage

- Keep the raw dump under the run ID. On the profiling host, first export
  compact operator counts, kernel durations and time windows, plus a manifest
  with units and the commands that produced them.
- Start analysis with the compact exports. Fetch a focused raw trace when an
  open question needs event ordering, dependencies or call stacks. Record
  checksums when raw evidence moves.
- Pair the formal profiler-disabled timing with the selected instrumented run
  by configuration. Compare both kernel busy-time union and uncovered time
  inside the first-to-last kernel span. An uncovered interval alone cannot
  identify which host activity caused it.
- If a kernel speeds up while end-to-end latency rises, test one controlled
  ablation at a time. For dynamic quantization, changing eligible layers can
  test activation quantization calls and shape effects while measurements of
  latency, memory and output fidelity expose the trade-offs.
