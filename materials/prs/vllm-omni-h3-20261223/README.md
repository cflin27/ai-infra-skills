# MiniMax-H3 reference encoding on Ascend 950DT

These five independent changes share [upstream ef319fde](https://github.com/vllm-project/vllm-omni/commit/ef319fdeb84c8342cc77d489cd4f0c6de3b9d51d). The table reports synchronized encoder calls. HTTP runs check media parity. [Exact revisions](sources.json) · [Replay instructions](reproduce.md) · [File hashes](manifest.json)

| PR | Measured scope | Base → candidate | Cost or limit |
| --- | --- | --- | --- |
| [#9467](https://github.com/vllm-project/vllm-omni/pull/9467) | [Six images with staging and offload](conv3.json) | 220.9 → 186.7 ms | Peak allocated 980.8 → 1062.2 MiB |
| [#9468](https://github.com/vllm-project/vllm-omni/pull/9468) | Resident video encoder on [A](norm1.json) and [B](normtest.json) | 24.118 → 23.916 s and 24.128 → 23.719 s | Peak reserved 5274 → 5874 MiB, allocated 5106 MiB |
| [#11003](https://github.com/vllm-project/vllm-omni/pull/11003) | [Eight ranks](multi3.json), streaming off → on | 5100 → 3460 MiB peak allocated per rank | 3.640 → 3.661 s, peak reserved 5278 MiB |
| [#10167](https://github.com/vllm-project/vllm-omni/pull/10167) | [Eight ranks](multi3.json), max 56 tasks per window | 3.635 → 3.178 s | Four windows per call. AllGather timed out at 168 tasks |
| [#11205](https://github.com/vllm-project/vllm-omni/pull/11205) | [Separate processes](pad2.json) and [same-model toggle](padpair.json) | 24.125 → 24.269 s and 24.120 → 23.994 s | 896 fewer empty pad calls. Timing direction depends on setup |

[Four-rank lifetime check](tile4.json) for [#11003](https://github.com/vllm-project/vllm-omni/pull/11003#discussion_r5029108683) compares streaming on before and after the per-clip change. Maximum allocated fell from 3472.6 to 3460.7 MiB. Both versions also ran streaming off. All conditioning hashes match. On two ranks the unmodified preparation path timed out at 860,160 input elements per rank in native AllGather. The eight- and four-rank runs use native HCCL throughout.

For [#10167](https://github.com/vllm-project/vllm-omni/pull/10167#discussion_r5029107330), the 168-task attempt reached a native AllGather timeout at 1,290,240 input elements per rank. The 56-task replay uses two complete clips per window on the same 28-tile geometry. Each of the eight ranks returned the same conditioning as the control. CPU tests separately check that gathered buffers can be released before the next window.

For #9468 the image batch means were 229.3 → 226.6 ms and 226.2 → 218.9 ms. The spreads overlap. Probes recorded 300 successful image and 5600 video fusions per batch. One video candidate block on A varied from 23.7 to 24.5 s. For #9467 the probe counted 396 eligible convolutions per batch. For #11205 the pad probe counted all six-element all-zero pad calls, 1568 → 672.

## Output checks

Each file below is the exact output shared by the matching arms. All requests used Ref2VA, 1 NFE and seed 3101. The single-card runs produced 107 frames at 832×480, 24 fps, with 32 kHz stereo audio. Each HTTP record includes status, wall seconds, download size, media hashes and API exit status.

- [Image MP4](image.mp4) and [records](image.json) for base and #9467, using the first public frame.
- [Video MP4](video.mp4) and [records](video.json) for base, #9468, #11205 and #11003, using a public video with audio.

Cold requests used separate cards with concurrent loading. Base and #11003 ran on different hosts. The single-card image pair took 217.97 and 217.59 s. Cold video requests took 54.12, 246.55, 104.72 and 217.52 s respectively. An initial baseline launch exceeded its health wait and returned no output. The successful retry allowed a longer startup. Each successful pair matched at MP4, RGB and PCM level. These timings include load interference and give no reliable request-level speedup estimate.

The first two-rank #10167 request at 832×480 reached the balanced encoder on both ranks. Both revisions returned HTTP 500 with HcclAllGather errors during denoising. A 1-second retry was rejected by the minimum duration check on both arms. Neither failed attempt is included in the output comparisons.

The [two-rank 256×256 retry](balanced.json) at four seconds completed with HTTP 200 on both arms. The candidate recorded two successful windows per rank (clip spans 0–2 and 2–4, task limit 4). The [107-frame MP4](balanced.mp4), RGB and stereo PCM were identical. The request took 27.80 → 24.92 s in this single pair. This smaller output checks the scheduling path and leaves the 832×480 denoising failure open.

## HTTP peak memory and latency

Each [pair](peaks.json) used the same public input, output size, seed and 1 NFE as its linked MP4. Each arm ran once on separate cards on the same host. The API reported peak reserved MiB on the primary worker. Times include concurrent host activity. Use these samples for memory and parity checks only.

| PR | Control → change | HTTP seconds | Peak reserved MiB |
| --- | --- | ---: | ---: |
| #9467 | convOff → convOn | 26.61 → 25.53 | 13706 → 13706 |
| #9468 | normOff → normOn | 53.65 → 52.71 | 17034 → 17634 |
| #10167 | balOff → balOn | 30.00 → 24.36 | 15496 → 15498 |
| #11003 | tileOff → tileOn | 135.88 → 54.53 | 17034 → 15474 |
| #11205 | padBase → padOn | 54.34 → 53.61 | 17034 → 17034 |

[Warm video requests](warm.json) used four services sharing a host. After a warmup, three synchronized starts averaged 63.13 s on base, 60.06 s with streaming, 52.96 s with fusion and 55.38 s with empty padding skipped. All 16 responses matched video.mp4 byte for byte. Base ranged from 51.08 to 71.62 s, so these data do not establish a request-level speedup.

[Reviewed revisions](revisions.json) map measured commits to later edits. For each changed production Python file, the parsed syntax tree including type comments matched the measured revision.

## Isolating the encoder changes

- #9467 at b000584b, [six images including staging and offload](convSwitch.json), off → on: 241.65 → 239.93 ms, six samples per arm with overlapping ranges. With [the same resident model](resident.json), alternating the two convolution methods gave 136.67 → 74.44 ms (−45.5%, ten batches per arm). The earlier 15.5% reduction including transfers varied across runs.
- #9468 at df080a04, [fusion off → on](normSwitch.json): 24.121 → 23.715 s for resident video (−1.68%, two samples per arm). The image batch including transfers took 244.88 → 245.35 ms, six samples per arm. The image results do not show a consistent benefit.

## Commit identity correction

[Original and corrected commits](commit-map.json) have identical Git trees for each pair. Measurements retain the original run IDs. Use the corrected commit for checkout. The public entries refer to the evidence repository.
