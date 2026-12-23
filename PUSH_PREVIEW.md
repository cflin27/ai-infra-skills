# Push Preview: AI Infra Skills

## MiniMax-H3 Ascend encoder checks on ef319fde

[Five PRs](materials/prs/vllm-omni-h3-20261223/README.md) share per-rank measurements, scoped timing, replay scripts and matching Ref2VA outputs. The records include native HCCL limits and separate cold-request results.

## MiniMax-H3 encoder residency on 3b04793d

Archive matched [video](https://github.com/vllm-project/vllm-omni/pull/9494) and [audio](https://github.com/vllm-project/vllm-omni/pull/11004) encoder measurements, reproduction scripts and identical Ref2VA outputs. The audio rerun covers decoder cleanup after an encoder cache error.

## Wrapper and offload hook lifecycle

Exercise a forward after teardown and after re-enable. Compare the target base and candidate, and check hook invocations and output parity. [Cache-DiT #1530](https://github.com/vipshop/cache-dit/pull/1530)

## Illustrated Ascend RFCs

Archive [18 design documents](materials/prs/ascend-inference-rfcs/) with 64 figures,
upstream revisions, selected measurements and a SHA-256 manifest.
Each RFC now links a design decision to an editable SVG and the relevant source revision.
The [ControlNet RFC](materials/prs/ascend-inference-rfcs/cache-dit/1530.md) uses paired inpainting outputs to separate adapter correctness from cache reuse error.

## Configuration-list PR validation

Add a concise lesson from [om-data #258](https://gitee.com/opensourceway/om-data/pulls/258) covering lightweight publication, actual CI path coverage, and file identity at publication and merge.

## PR workflow improvement checkpoint

PR URL intake includes one workflow review at the completed delivery milestone.
A later verified merge adds new evidence and lessons to the existing record.
Intermediate handoffs record progress and evidence.

## Cross-project local use

Documents user-level skill discovery, one checkout for multiple projects, and
the path for promoting reproducible lessons into existing skills.

## Cache-DiT Contribution Workflow

Updates existing skills with public interface checks, post-merge retrospectives,
authorized accelerator sharing probes, remote-first profile summaries, and
review-ready evidence bundles. Adds a lesson on public entry point parity from
[Cache-DiT #1474](https://github.com/vipshop/cache-dit/pull/1474)
and [#1475](https://github.com/vipshop/cache-dit/pull/1475).

## Cache-DiT #1494 Local CI Gate

Adds a pre-push local-CI gate to Open PR Maintenance and a public lesson on
reproducing PR-triggered workflows on the final candidate SHA. The YAPF fix on
[#1494](https://github.com/vipshop/cache-dit/pull/1494) passed local pre-commit,
CPU tests, strict MkDocs, wheel build, and all four remote checks.

## MiniMax-H3 Audio Preparation Comparison Update

Adds the public CC0 creek GIF for
[vllm-project/vllm-omni#11005](https://github.com/vllm-project/vllm-omni/pull/11005)
with baseline `085d7dba` on the left and candidate `317201fa` on the right.
The media index records the transcode and checksums and identifies the candidate
shown in each archived animation.

This update adds the public archive, the selected formal evidence records and one
evidence lesson for a cross-clip video-VAE tile-balance scheduler in
`vllm-project/vllm-omni`.

## Current Update: MiniMax-H3 Cross-Clip Video VAE Tile Balance Archive

Adds a public PR archive, the selected formal evidence records and one lesson.
No private hosts, paths, logs, checkpoints, media, or internal case names are
included.

- `materials/prs/vllm-omni-10167-h3-vae-tile-balance/` (new): public archive for
  [vllm-project/vllm-omni#10167](https://github.com/vllm-project/vllm-omni/pull/10167),
  an opt-in scheduler that distributes complete reference-video clip/tile tasks
  across the video-VAE parallel ranks. Covers the design and fallback matrix,
  the eight-rank native Stage0 hit, the public Ref2VA precision comparison, the
  formal VAE stage gate, the 50 NFE end-to-end guard, the lifecycle evidence,
  public input sources and the stated limits (allocator peak versus device HBM,
  stage-only speedup with a zero-crossing end-to-end interval, warmup-versus-
  formal observation, unverified complete checkpoint revision, one-host scope).
- `materials/prs/vllm-omni-10167-h3-vae-tile-balance/evidence/pr10167/` (new):
  selected machine-readable results — per-request statistics, per-pair
  precision, latent comparisons, input manifest and identity records — with the
  source archive checksum and per-file `SHA256SUMS`. The run's internal
  execution records are not included.
- `materials/prs/vllm-omni-10167-h3-vae-tile-balance/assets/` (new): the
  synchronized left-baseline/right-candidate Ref2VA GIF (124 frames, 672×192),
  its metadata, checksums and the FFmpeg transcode command.
- `lessons/staged-native-execution-evidence.md` (new): the first native operator
  call as its own rung, signature-preserving instrumentation, a second stage
  that exits by signal on a clean shutdown, measurement hooks as part of the
  guard, peak scope as part of the claim, and warmup-versus-formal output
  checks.
- `lessons/README.md` and `materials/prs/README.md`: indexes updated.

Revision notes:

- The early 39/156/312-frame component A/B is linked to the public frozen
  reproduction tree and labeled as a different runtime lane; it is not the
  formal 50 NFE harness.
- The formal 50 NFE claims link to the public machine-readable evidence; the
  full formal harness commands and machine-specific execution records stay
  internal and are not part of the archive.
- No-audio and audio-retained negative HTTP statuses are recorded explicitly in
  both arms, and the lossless conclusion is limited to the tested samples.
- The comparison media is published as a silent GIF derived from the accepted
  MP4; RGB/PCM metrics come from the original output files.

The archive branch is based on the current public `main` and is pending
publication. The PR remains Draft; its revised description is prepared but not
yet posted.

## Previous Update: MiniMax-H3 Streamed Reference-Video Tile Archive

Adds a public PR archive and one lesson for a streamed input stage. No private
hosts, paths, logs, checkpoints, media, or internal case names are included.

- `materials/prs/vllm-omni-11003-h3-stream-tile/` (new): public archive for
  [vllm-project/vllm-omni#11003](https://github.com/vllm-project/vllm-omni/pull/11003),
  an opt-in path that uploads only each rank's reference-video tiles. Covers the
  design, the eight-rank functional A/B, the public Ref2VA precision comparison,
  the stage and end-to-end performance gates, the public input source and the
  stated limits (allocator peak versus device HBM, latency-neutral confidence
  interval, same-host interference, 1-NFE smoke-only boundary).
- `lessons/streamed-stage-evidence.md` (new): proving a streaming or staged
  input change — hit counters before timing, content equality against the
  ordinary path, explicit fallback checks, allocator-versus-device memory
  naming, per-layer A/A calibration, neutral reporting when a CI includes zero,
  runtime log-scope verification, concurrent-workload records, and unprivileged
  container identity.
- `lessons/README.md` and `materials/prs/README.md`: indexes updated.

Revision after independent review:

- Reproduction pins both arm SHAs and the version-pinned recipe and fixture
  instead of a floating branch tip; the broad `pytest` directory command is
  labeled an independent reproduction entry, not the recorded test set.
- Correctness rows label the rows hashes as prefixes, and CPU 159/130 counts are
  recorded as reused from an earlier same-commit container run.
- Performance records one warm-up plus five formal samples per A/A and ABBA
  block (ten formal samples per arm), both VAE confidence intervals as
  including zero, the 3% regression-guard verdict, and the full-request
  allocated-flat / reserved −0.2187% boundary.
- `review-response.md` classifies the #10167 `encode_video` conflict as
  deferred, the stack-tiling real-path coverage as CPU-test evidence, the
  plain-callable `__globals__` lookup, and the contiguous-wrapper item as not
  adopted / disputed.
- Adds the 124-frame side-by-side GIF from the silent comparison. Audio
  metrics come from the original outputs.

## Previous Update: MiniMax-H3 Audio Encoder Staging Archive

- Adds the [#11004 PR archive](materials/prs/vllm-omni-11004-h3-audio-encoder-staging/README.md), including the
  design, tested weight placement, six paired 50 NFE comparisons, measured
  allocator savings during encoding, and full-request results.
- Adds the [stage-scoped residency lesson](lessons/stage-scoped-residency-evidence.md)
  on proving that the encoder-only scope ran and keeping its measurements
  intact when the decoder runs later. Both public indexes are updated.

## Previous Update: Same-Version Noise Baselines

This update builds on the experiment, device, and exit-audit lessons. It adds
guidance on same-version noise baselines, request-timeline attribution, and
device-time accounting, and documents the screening evidence for timing an
optional fast path and the evidence needed to report device occupancy.

Adds one lesson and updates three documents, four files in total. The lesson is
distilled from a same-version control run whose evidence is not published yet.
The related public context is
[vllm-project/vllm-omni#9468](https://github.com/vllm-project/vllm-omni/pull/9468).
Two public artifacts are cited separately and are not interchangeable. The
shared Ref2VA input and request protocol for this batch of runs comes from
[cflin27/vllm-omni@9483ed9](https://github.com/cflin27/vllm-omni/tree/9483ed912963662b7a9d5220a0d200e2060c6761),
and the comparison records already in that commit tree were built for #9467 and
#9494. The historical Ascend910B4 component measurements come from the public
reproduction bundle
[cflin27/vllm-omni@4a4017db](https://github.com/cflin27/vllm-omni/tree/4a4017db17710f2ce297d5b7f4ca640c3b44e0b4)
that the #9468 PR body links, whose `pr9468-native/` subdirectory holds a single
public image-condition 1 NFE precision case. Neither artifact supplies a noise
reference for the other's scope, and no case-specific numbers, hosts, logs,
paths, or device assignments are included.

- `lessons/same-version-noise-baseline.md` (new): the protocol scope an entry
  describes and must keep attached when reused — a single-step (1 NFE) image
  run without CPU affinity binding stays scoped to that protocol and does not
  calibrate a 50 NFE workload, fused-operator timing, stage-only component
  measurement, or a protocol carrying stage synchronization or profiling;
  independent service starts kept separate, with the formal request count, the
  pair count, and the block count reported so a pooled standard deviation's `N`
  is not read as a pair count, and only the between-start mean difference
  compared across starts; named percentage denominators with version-order and
  run-order percentages side by side; the absolute difference at the same level
  and that level's absolute envelope used to judge resolution, the signed range
  used to check direction, and block means and single pairs each read against
  their own range, so comparable magnitude is not read as a reproduced
  run-position effect or as code causality, while the candidate effect stays
  indistinguishable from the protocol's own drift; `not applicable` only when
  the run did not hit the gated fast path, with an install count of `0`, a
  measured zero call count in the request scope, and a count never collected
  kept apart, and `undetermined` when it was hit but the same protocol's band
  covers the delta; the A/A magnitude as this measurement's resolution limit,
  with sampling stopped on the rule agreed before the run; and the separate exit
  and resource boundary — per-process records from the actual reaper, a negative
  value read as a signal only on interfaces that encode signals as negative
  return codes (a Python `subprocess` return code or
  `os.waitstatus_to_exitcode()`), while `WIFSIGNALED(status)` only tests signal
  termination and `WTERMSIG(status)` returns the positive signal number,
  coverage as a fraction with `not retained` rows left unfilled, and resource
  release as a verdict separate from clean exit.
- `lessons/experiment-methodology.md`: adds the same-version noise baseline
  method and points to the new lesson, plus a device-time and retained-capacity
  rule that unions evidenced formal-request intervals card by card under
  anonymous stable card labels, sums the per-card seconds into card hours,
  forbids adding group products when groups share a card or merging time before
  sizing the device set, requires holding evidence that covers the whole
  interval instead of two endpoint samples, and counts only the guaranteed
  inner interval when a verified clock mapping has bounded error. Launch order
  alone leaves overlap possible. The window table records each window's own
  endpoints and clock domains, marks windows with missing endpoints unavailable,
  and keeps first verified hold and confirmed release as audit boundaries.
  Comparing reservation card-hours with the formal lower bound requires full
  interval containment and the same device set. The floor excludes preparation
  and cleanup.
- `lessons/README.md`: index updated.
- `PUSH_PREVIEW.md`: preview section updated for this four-file update.

## Previous Update: Request Timeline Attribution and Coverage Ledger

Adds one lesson and updates seven documents, eight files in total. The lesson is
distilled from an internal validation round whose evidence is not public yet.
The related public source is
[vllm-project/vllm-omni#9468](https://github.com/vllm-project/vllm-omni/pull/9468),
an eight-card Ascend A/B; it is related context, not the source of this update,
and no case-specific numbers, hosts, logs, or device assignments are included.
The #9468-specific public reproduction bundle is
[cflin27/vllm-omni@4a4017db](https://github.com/cflin27/vllm-omni/tree/4a4017db17710f2ce297d5b7f4ca640c3b44e0b4),
listed in that PR body: its `pr9468-native/` case covers public image-condition
1 NFE precision, and it supplies no request-timeline or packaging measurement.
The shared public Ref2VA material is
[cflin27/vllm-omni@9483ed9](https://github.com/cflin27/vllm-omni/tree/9483ed912963662b7a9d5220a0d200e2060c6761);
its request examples were built for #9467 and #9494, so it traces common inputs
only and is not a #9468 case source.

- `lessons/request-timeline-attribution.md` (new): the process and device
  ownership prerequisite anchored at the first public request or a named sync
  point inside the window — a host process-to-card snapshot reconciled on two
  axes, the card and container device node against the grant and the holder PID
  with start time against this arm's process identity, with the checkpoint
  marker and role retained, the before-launch grant and after-cleanup check as
  endpoints only, a short-lived process between the two sample points still a
  coverage limit, and attribution undetermined when either reconciliation, the
  mapping, or an outside holder leaves the window unconfirmed — host interval
  decomposition with named owners, per-arm clock verification, an explicit
  unattributed remainder with a separate arithmetic closure error, equal numbers
  of AB and BA order blocks reported separately, the attribution rule (a
  candidate-owned excess with the same direction under reversal supports a
  targeted follow-up; a causal conclusion needs a control that isolates the code
  difference; an order-flipped packaging or API-preparation excess is written as
  attribution undetermined), per-arm pre-packaging RGB24/PCM hashes taken before
  the shared encoding step with a fixed encoding configuration, a saved
  read-only raw-byte payload that both replay arms read and independently
  re-hash against the saved payload hash (matching each other alone is not
  enough; the hash verifies the shared payload and does not replace it),
  controlled replay of the suspect interval with a fixed thread and CPU
  configuration and equal numbers of AB and BA interleaved units recorded by
  order, a fixed-process rule covering both one shared process and one resident
  process per arm that reports only the arm difference and run-position
  association, non-reproduction scoped to the replay conditions, and the
  coverage ledger.
- `lessons/experiment-methodology.md`: adds the request timeline attribution
  method and points to the new lesson.
- `lessons/validation-evidence-discipline.md`: adds the coverage ledger (process
  exits, resolved import paths, counters present in the run, request
  reconciliation) and the rule that `not collected` is not zero.
- `lessons/shutdown-and-exit-audit.md`: adds covered-versus-total process
  coverage with the uncovered groups named.
- `lessons/README.md`: index updated.
- `skills/performance-experiment-lifecycle/SKILL.md`: timeline collection in
  formal timing, two-axis ownership reconciliation at the sync point, request
  timeline and closure tables, equal numbers of AB and BA blocks reported
  separately by order, the attribution rule, and the fixed-process limit.
- `skills/performance-experiment-lifecycle/references/experiment-report-template.md`:
  a process-to-card reconciliation table with a holder-identity column, an
  attribution verdict per failing row that selects attribution undetermined for
  an order-flipped packaging or API-preparation delta, the controlled replay
  record with per-arm pre-packaging media hashes and a saved read-only raw-byte
  payload whose per-arm read-back hashes are checked against the saved payload
  hash, equal AB and BA replay units recorded by order, the fixed-process rule
  covering both one shared process and one resident process per arm (only the
  signed arm difference and its run-position association in the `Notes` column
  are reported; per-arm means and ranges stay blank for those rows), a two-arm
  statistics requirement and cross-block summary scoped to blocks that start a
  new independent process for each arm, a fixed encoding configuration,
  pre-packaging media hashes in the media output contract, and a coverage-ledger
  limit.
- `PUSH_PREVIEW.md`: preview section updated for this eight-file update.

## Previous Update: Fast-Path Screening and Device Occupancy

This seven-file update adds general validation guidance.

- `lessons/device-gating-evidence.md` records scoped hit confirmation before
  timing and the evidence that closes an excluded-device fallback check.
- `lessons/shutdown-and-exit-audit.md` defines observed occupancy endpoints,
  unfinished blocks, and the evidence for a duration lower bound.
- `skills/accelerator-process-safety/SKILL.md` adds the occupancy record to
  cleanup.
- `skills/open-omni-inference/SKILL.md` adds hit and fallback checks.
- `skills/performance-experiment-lifecycle/SKILL.md` adds hit confirmation
  to screening.
- `skills/performance-experiment-lifecycle/references/experiment-report-template.md`
  adds timing applicability and a per-group occupancy table.
- `PUSH_PREVIEW.md` records this update.

## vLLM-Omni #9467 precision GIF

Adds a synchronized 50 NFE comparison for
[vllm-project/vllm-omni#9467](https://github.com/vllm-project/vllm-omni/pull/9467)
using six frames from the public Ref2VA demo. It shows the baseline on the
left and the candidate on the right. The PR reports precision from the
original outputs.

- [Six-image comparison](materials/prs/vllm-omni-9467-h3-t1-conv3d/assets/pr9467-images-50nfe-baseline-candidate.gif)

## vLLM-Omni #9494 precision GIFs

Adds three synchronized 50 NFE comparisons for
[vllm-project/vllm-omni#9494](https://github.com/vllm-project/vllm-omni/pull/9494).
Each shows the baseline on the left and the candidate on the right, using the
same public input, seed, and parameters. The GIFs are silent presentation
encodes. The PR reports precision from the original outputs.

- [Six images](materials/prs/vllm-omni-9494-h3-vae-encoder-staging/assets/pr9494-images-50nfe-baseline-candidate.gif)
- [Video with an audio track](materials/prs/vllm-omni-9494-h3-vae-encoder-staging/assets/pr9494-video-50nfe-baseline-candidate.gif)
- [One frame with extracted audio](materials/prs/vllm-omni-9494-h3-vae-encoder-staging/assets/pr9494-audio-50nfe-baseline-candidate.gif)

## vLLM-Omni #9468 GroupNorm + SiLU archive

Adds `materials/prs/vllm-omni-9468-h3-gn-silu/`, a public-safe archive for
[vllm-project/vllm-omni#9468](https://github.com/vllm-project/vllm-omni/pull/9468),
which fuses MiniMax-H3 encoder GroupNorm and SiLU on Ascend 910B devices behind
a device-name gate. It records:

- the public base and candidate commits, the public model revision, and the
  public input/protocol artifact;
- the installation and call eligibility checks. The installer checks for a
  callable vendor operator before querying the target device name. A rejected
  installation preserves the checkpoint `forward` and install markers. After
  installation, the bound private forward delegates ineligible calls to the
  original `norm_silu`.
- CPU regression on both arms, the per-device-class coverage table
  (`fallback verified` for the tested device, `not covered` for 910B and
  `910_93`/`910C`), and the rule that a fallback run is not a fast-path
  qualification;
- paired end-to-end precision for image and video conditioning at 1 and 50 NFE.
  Original MP4 hashes match for all 12 measured and 4 warmup pairs. The first
  measured pair per case has RGB24 and PCM maximum difference 0, per-frame RGB
  PSNR ∞, and raw YUV SSIM 1.000000.
- the earlier-revision fused-path component A/B (0.875% / 0.635% encoder wall
  time, exact arrays), kept separate from end-to-end latency;
- the end-to-end latency observations on the fallback device, including the
  image 1 NFE launch-order blocks with the cause of variation undetermined;
- the encoder force-kill / missing per-rank exit-code limitation, shared by both
  arms;
- four side-by-side GIFs and the public maintainer reply links.

It also adds the entry to `materials/README.md` and `materials/prs/README.md`,
and cross-references the older six-PR archive. No private media, prompts, raw
logs, hostnames, paths, device assignments or credentials are included.

Commit subject for this update:

```text
Add vLLM-Omni #9468 GroupNorm + SiLU PR archive
```

## Previous Update: Generated Output Identity and Container Input Access

Adds one lesson and updates nine documents, ten files in total. The related
public case is
[vllm-project/vllm-omni#9467](https://github.com/vllm-project/vllm-omni/pull/9467),
whose frozen input package
([cflin27/vllm-omni@9483ed9](https://github.com/cflin27/vllm-omni/tree/9483ed912963662b7a9d5220a0d200e2060c6761))
fixes the request inputs and parameters used by a paired comparison. Citations
stay within what those public pages state: local per-process exit records,
host-side ownership snapshots, and raw run artifacts are not published and are
not included; the exit guidance remains general method.

- `lessons/generated-output-identity.md` (new): the three artifact layers (raw
  tensor with original dtype, raw container, re-encoded display copy), pairing
  by request index and reported request ID instead of a content-hash set, file
  hash versus content hash, the scope of a warmup export, and minimum
  per-request parity rows for tensor and decoded media.
- `lessons/validation-evidence-discipline.md`: adds container input
  accessibility — the read-only source mount and the input copy checked
  separately, host absolute symlinks that fail inside the container, an
  independent input copy hashed against the public manifest, and a network
  fallback recorded as an environment failure.
- `lessons/experiment-methodology.md`: adds tensor/media export as a separate
  block from formal timing and requires naming which block supplied the parity
  artifacts and which supplied the timing samples.
- `lessons/shutdown-and-exit-audit.md`: adds wait records persisted by the
  actual reaper after it completes each OS wait and before its own exit,
  including descendants it re-adopts after the launcher exits, a per-rank
  `not retained` decision taken from whether that rank's own OS wait record was
  retained, and resource release as a verdict separate from clean exit. Also
  drops the earlier claim that a manager killed by signal leaves its child ranks
  without a usable code: their rows follow their own records.
- `lessons/README.md`: index updated.
- `skills/accelerator-process-safety/SKILL.md`: the shutdown audit persists each
  parent's OS wait record in the actual reaper after the wait completes and
  before that reaper exits, with a host supervisor that takes over an orphan
  after the launcher exits still owning the wait.
- `skills/accelerator-process-safety/references/shutdown-audit.md`: reaper-parent
  coverage with records persisted before exit, the per-rank `not retained` rule,
  and the separate resource-release verdict.
- `skills/open-omni-inference/references/public-validation-ladder.md`: raw tensor
  dtype, request-ID pairing, raw versus display media at the public-request
  rung; export versus timing at the formal-evidence rung; reaper-persisted waits
  and the per-rank `not retained` rule, plus resource release as a separate
  verdict, at the exit rung.
- `skills/performance-experiment-lifecycle/references/experiment-report-template.md`:
  a generated-output-identity table, request-ID pairing and raw-output media
  rows in the correctness table, the export-versus-timing note, and the exit
  paragraph's reaper persistence and per-rank `not retained` rule.
- `PUSH_PREVIEW.md`: preview section updated for this ten-file update.

## Previous Update: Device Numbering, Peak Scope and Output Alignment

Adds one lesson and updates twelve documents, thirteen files in total. The
related public case is
[vllm-project/vllm-omni#9467](https://github.com/vllm-project/vllm-omni/pull/9467),
whose page and frozen input package
([cflin27/vllm-omni@9483ed9](https://github.com/cflin27/vllm-omni/tree/9483ed912963662b7a9d5220a0d200e2060c6761))
publish the component boundary, the public inputs, and a deterministic request
check. Citations in this update stay within what those pages state: per-process
exit rows, host-side ownership snapshots, staged-run peaks, and a device-node or
access-policy record are not published there, so they appear only as general
method. No private paths, hosts, logs, device assignments, or raw artifacts are
included.

- `lessons/device-numbering-and-ownership.md` (new): the numbering layers (host
  physical card, container device node, index accepted by the installed
  runtime's visibility selector, framework index after masking), device access
  authorization as a pre-probe gate (device node presentation and mapping, a
  devices cgroup or permission policy, and a failed pre-check when the effective
  access scope cannot be confirmed) kept separate from runtime visibility (which
  devices it selects within the accessible set), why a correct visible count is
  not ownership evidence, the wrong-card and empty-set failure modes written as
  hypothesis examples rather than reported cases, retained host enumeration as a
  stack-specific compatibility case rather than a general rule, host-side
  process-to-card snapshots, idle checks before launch and after cleanup, and
  reporting devices by role.
- `lessons/experiment-methodology.md`: adds allocator peak scope (per-runner
  reset, nested reset, and read boundary; branches covered; per-request
  aggregation; allocated versus reserved; component versus full-request versus
  offload residue; warmup exports separated from formal timing) and native
  output alignment (frame-count rounding, latent extent check, decoded metrics
  versus container hashes, shared warmup-versus-formal differences), with source
  notes that stay within the published component record.
- `lessons/validation-evidence-discipline.md`: adds the worker interpreter path
  and alias check, resolved framework and SDK import paths, and the rule that a
  read-only source tree is never the runtime working directory.
- `lessons/shutdown-and-exit-audit.md`: adds capture of the parent's wait record
  by the process that actually reaps the child, persisted after that OS wait
  completes and before the reaper exits, and cites
  the public #9467 note that matched request outputs came with finalizer errors
  and no established clean shutdown, without per-process detail. That public
  check is a generic single-stage 1 NFE request, so a staged service's native
  shutdown stays unverified there.
- `lessons/README.md`: index updated.
- `skills/accelerator-process-safety/SKILL.md` and its references: device access
  authorization before probes (node mapping plus the effective access policy,
  failing the pre-check when unconfirmed) and then numbering in the launch gate
  and ownership evidence, per-card idle recheck after cleanup, wait-record
  capture location, and checklist fields for authorization, selector and
  framework indices, host process-to-card mapping, and interpreter path.
- `skills/performance-experiment-lifecycle/SKILL.md` and
  `references/experiment-report-template.md`: allocator peak scope in formal
  timing and reporting, an allocator-peak-scope table, a media output contract
  table, decoded metrics versus container hashes, warmup-versus-formal rows, and
  a parity-source limit.
- `skills/open-omni-inference/SKILL.md` and
  `references/public-validation-ladder.md`: device access authorization before
  the probe rung, the container device node to host card mapping resolved
  separately from the selector and masked-framework indices (the installed
  selector's index is authoritative, and host numbering is reusable only after
  that mapping is verified on the implementation), interpreter and resolved
  import paths at construction, recorded output alignment at the public-request
  rung, and allocator peak scope plus warmup-export parity at the
  formal-evidence rung.

## Previous Update: Device-Gating, Order-Block and Exit-Authority Rules

Adds one lesson and updates eight documents, nine files in total. Distilled from
internal validation review of a capability-gated optimization; that evidence is
not public yet, so no per-case source link is cited here and the rules stay
general. A public case link is added in `materials/prs/<topic>/` only after the
evidence is accepted for publication. No case-specific paths, hosts, logs,
commits, device assignments, or unpublished source are included.

The review revision records the intended and the excluded device classes as
separate rows, reserves `not covered` for a device that was not run, reports
each order block with both arms' mean and range plus the arms' startup and
container isolation, keeps causality undetermined when only one arm moves, and
labels a warning shared by both arms as a shared observation with an unknown
root cause.

- `lessons/device-gating-evidence.md` (new): the two claims of a
  capability-gated fast path, one row per device class (intended device versus
  excluded families), per-device evidence (raw query string, gate decision,
  install count, per-scope call counts, parity, side effects), the rule that
  zero fast-path activity proves routing only and that fallback acceptance needs
  baseline parity plus an install side-effect check, no bridging across device
  families, stubbed-backend tests versus real decisions, and the fixed verdict
  vocabulary in which `not covered` means only that the device was not run.
- `lessons/experiment-methodology.md`: adds order-confounded cells and
  independent order-swapped blocks (own warmup and gate, never pooled, arm order
  listed as one possible factor, original regression retained, non-reproduction
  kept causal-undetermined, block-selection guard, pre-registered decision rule,
  recorded arm isolation, and the same-arm comparison across blocks that keeps
  causality undetermined when only one arm moves) and the rule that a later
  block never deletes an earlier regression.
- `lessons/shutdown-and-exit-audit.md`: adds exit codes taken from the parent or
  supervisor wait record, worker self-reports kept in a separate column, `not
  retained` rows, scoped acceptance wording, a warning count checked separately
  from the missing codes, and shared-warning handling (a shared observation with
  an unknown root cause) judged against the pre-fixed exit requirement.
- `lessons/README.md`: index updated.
- `skills/accelerator-process-safety/references/shutdown-audit.md`: parent wait
  records versus worker self-reports, `not retained` rows, the shared-observation
  wording, and the separate warning-count check in the per-process and reporting
  checklists.
- `skills/open-omni-inference/SKILL.md` and
  `references/public-validation-ladder.md`: capability-gated paths recorded per
  device class at the agile A/B rung, with fallback acceptance split from routing
  and `not covered` reserved for an untested device; device-family scoping of
  every number at the formal evidence rung, and parent-recorded exit rows at the
  exit rung.
- `skills/performance-experiment-lifecycle/references/experiment-report-template.md`:
  a capability-gating table with a side-effect column, an order-block table with
  per-arm mean and range plus an arm-isolation column and the causal-undetermined
  verdict wording, and a process-exit table that records the source of each exit
  code and keeps worker self-reports separate.

## Previous Update: Experiment and Exit-Audit Lessons

Adds one lesson and one skill reference, and updates six documents, eight files
in total. Derived from a public PR thread and internal validation; no
case-specific paths, hosts, logs, commits, or unpublished source are included.

- `lessons/shutdown-and-exit-audit.md` (new): the five exit evidence layers
  (request result, supervisor return, per-process code, shutdown trace, resource
  release), signal exits such as `-9`, grace-period timeout plus force-kill,
  control comparison, claim scope per configuration, and reporting the shutdown
  gap beside the passing numbers.
- `lessons/experiment-methodology.md`: adds cold-request versus steady-state
  discipline (separate startup blocks, both execution orders, no causal claim
  from order-confounded samples) and component-level A/B rules (both orders
  reported separately, actual component load counts, parity and exit records).
- `lessons/validation-evidence-discipline.md`: adds stage scope of a claim
  (collectives, component parity, full request are separate stages), request
  contracts and expected-rejection cases, whole-repository hook checks with a
  complete git tree, and CPU communication tests versus accelerator-backed tests.
- `lessons/README.md`: index updated.
- `skills/accelerator-process-safety/SKILL.md` and
  `references/shutdown-audit.md`: shutdown audit after stopping any multi-process
  service, with a per-process exit and resource-release checklist.
- `skills/open-omni-inference/references/public-validation-ladder.md`: adds a
  final rung for exit and resource release.

## Previous Update: vLLM-Omni PR #11005 audio-overlap archive

Adds `materials/prs/vllm-omni-11005-h3-audio-overlap/`, a public-safe archive
for [vllm-project/vllm-omni#11005](https://github.com/vllm-project/vllm-omni/pull/11005),
which overlaps MiniMax-H3 CPU audio preprocessing with visual encoding on the
Ascend encoder leader. It records:

- the public commits (`80d6b6fc` candidate, `085d7dba` no-overlap baseline,
  `9b753874` target-branch control) and the fixed Ref2VA request;
- the 8-NPU end-to-end contract (120/120 formal requests on the FFmpeg
  `testsrc2`/`aevalsrc` synthetic reference, within-noise latency deltas, no
  end-to-end speedup claim) and the single-NPU `encode_media` component result on
  the public PyTorch synthetic tensors;
- bit-exact 107-frame precision evidence on the public synthetic benchmark pair
  (max absolute RGB difference 0, PSNR inf, SSIM 1.000000, identical PCM and MP4
  hashes);
- a natural-scene demonstration pair on a 10.000-13.000 s excerpt of the public
  CC0 1.0 Commons clip `StreamOfFlowingWater.webm`: source SHA-1/SHA-256, excerpt
  window and input hashes, prompt, seed 3101, observed two-call-per-arm CPU
  44.1 -> 32 kHz resampling coverage, and an identical 107-frame/PCM/MP4
  comparison. It adds no timing number. The only published presentation file
  is the synchronized GIF under `assets/` (left Baseline, right PR); the trimmed
  inputs and the two original output MP4s are not published;
- `assets/stream-baseline-vs-pr.gif`: 512x292, 107 frames, 4.460 s, infinite
  loop, silent, 9,861,406 bytes, transcoded from the accepted comparison MP4 by
  the included `assets/stream-gif.sh`. `assets/README.md` records the identity and
  transcode parameters; `assets/SHA256SUMS` covers the three asset files;
- public FFmpeg `testsrc2`/`aevalsrc` and PyTorch input recipes with SHA-256
  values, plus the no-device unit-test result and its pre-existing allocator
  failure;
- reproduction commands split into the source tree (CPU tests) and the archive
  directory (inputs, then one request per arm saved as `baseline.mp4` and
  `candidate.mp4` before comparison);
- the internal review iteration and unresolved limits (no TTFT, no 50-NFE
  quality run, fixed quantization/device lane).

It also adds the new entry to `materials/README.md` and `materials/prs/README.md`.
No private media, raw logs, hostnames, paths or credentials are included.

## Previous Update: Validation Evidence Lessons

Adds one lesson file and extends the skills it maps to. No case-specific paths,
hosts, logs, commits, or unpublished source are included.

- `lessons/validation-evidence-discipline.md` (new): execution identity
  including model hierarchy and checkpoint shards, the device probe ladder
  (enumeration, tensor plus synchronize, collective, target collective,
  decodable request), runtime parameter ranges, non-reproduction is not a fix,
  candidate failure triage, and read-only source with a separate writable
  work directory.
- `lessons/experiment-methodology.md`: adds measurement layers (sub-stage,
  host call interval, full request), timing hygiene (independent warmup, fixed
  host parallelism, kept tail samples, small-sample percentiles), and per-round
  promotion gates versus pooled statistics.
- `lessons/README.md`: index updated.
- `skills/performance-experiment-lifecycle/SKILL.md` and references:
  `references/async-overlap-validation.md` now separates host call interval from
  kernel time and requires overlap inside the critical path;
  `references/experiment-report-template.md` gains a per-round gate table and a
  measurement-layer table.
- `skills/source-identity-audit/SKILL.md` and
  `references/identity-record.md`: record the model class the loader resolves
  and checkpoint revision/shard count, with matching red flags.
- `skills/open-omni-inference/SKILL.md` and
  `references/public-validation-ladder.md`: read-only source plus writable work
  directory, device probes before service startup, runtime-accepted parameter
  ranges, non-reproduction wording, and candidate failure reporting.

## Purpose

Initialize `cflin27/iskill-archive` as an open repository for reusable skills
and public contribution material. The repository is designed around
`AGENTS.md` as the only required human entry point.

## Content To Push

- `AGENTS.md`: concise repository policy, navigation, and publication checklist.
- `README.md`: minimal pointer to `AGENTS.md`.
- `skills/ascend-profile-analysis/`: public-safe profiling workflow distilled
  from reusable Ascend/vLLM profiling practice, with source basis linked to
  [Ascend/MindIE-SD `.agents/skills`](https://github.com/Ascend/MindIE-SD/tree/dev/.agents/skills).
- `skills/performance-experiment-lifecycle/`: public-safe experiment lifecycle
  for agile screening, formal profiler-disabled timing, and independent
  profiling, plus method references for cache, async overlap, allocator state,
  and precision/determinism.
- `skills/accelerator-process-safety/`: public-safe ownership checks for
  accelerator devices, ports, services, and cleanup.
- `skills/source-identity-audit/`: source, package, import, wheel, and overlay
  identity audit workflow.
- `skills/public-artifact-archive/`: public-safe archive workflow for
  validation and PR evidence.
- `skills/open-omni-inference/`: public Omni inference validation workflow using
  isolated environments and public inputs; marked as public workflow
  distillation until concrete public PR archives provide per-case source links.
- `skills/open-pr-maintenance/`: PR review, revision, validation, reply, and
  archive workflow for open-source PRs; marked as public workflow distillation
  until concrete public PR archives provide per-case source links.
- `lessons/`: public-safe lesson index, experiment-methodology lessons, and
  reusable lesson template.
- `materials/`: public-safe PR/RFC/validation archive policy and templates.
- `materials/prs/_example-public-pr/`: clearly labeled example skeleton for a
  future public PR archive; it is not real validation evidence.
- `materials/prs/vllm-omni-h3-ascend-prs-20261112/`: public-safe archive for
  six cflin27 MiniMax-H3 Ascend PRs in `vllm-project/vllm-omni`, summarizing
  public reproduction links, validation results, limits, and review responses.

## Explicitly Excluded

- Local private patches and unpublished source changes.
- Private prompts, datasets, cases, checkpoints, or media.
- Raw local experiment logs, profiler dumps, videos, or internal output trees.
- Credentials, tokens, cookies, hostnames, ports, personal paths, and complete
  environment dumps.
- Claims that depend on private-only validation.

## Source Distillation Notes

The initial skills are distilled from local workflow patterns, not copied from
private project-specific skills. Project-specific names, fixed paths, internal
case identifiers, and private runtime assumptions were replaced by portable
public rules and templates. The profile skill includes an explicit public
source basis. The experiment lifecycle skill captures the generic local
agile/formal/profile method without private cases or paths. Future skills and
material archives should carry source links at the skill or per-archive level.

## Push Target

Push updates to:

```text
https://github.com/cflin27/iskill-archive
```

Commit subjects for this update, oldest first

```text
Document device gates, run order, and process exit evidence
Clarify device coverage and A/B reporting
Document device numbering, peak scope, and native output alignment
```

## Pending: MiniMax-H3 Streamed Tile PR Archive

Commit subject for the pending archive update:

```text
Add MiniMax-H3 streamed tile PR archive and stage evidence lesson
```

Follow-up revision commit subject for the same pending archive (fix
reproduction pinning, review-response classification, and evidence wording):

```text
Revise MiniMax-H3 streamed tile archive after independent review
```

## vLLM-Omni PR #9468 precision comparison GIFs

Adds four 124-frame, silent side-by-side animations under
`materials/prs/vllm-omni-9468-h3-gn-silu/assets/` for
[vLLM-Omni PR #9468](https://github.com/vllm-project/vllm-omni/pull/9468).
They show the baseline on the left and the candidate on the right for image
and video conditioning at 1 and 50 NFE, using the
[public Ref2VA inputs](https://github.com/cflin27/vllm-omni/tree/9483ed912963662b7a9d5220a0d200e2060c6761).
The animations are resized for display. The precision measurements use the
original output files.
