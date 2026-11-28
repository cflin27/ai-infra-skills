# Presentation media

These synchronized public creek comparisons show the baseline on the left and
the candidate on the right for [vllm-project/vllm-omni#11005](https://github.com/vllm-project/vllm-omni/pull/11005).

## Candidate `317201fa`

| Item | Value |
| --- | --- |
| File | [`stream-baseline-vs-317201fa.gif`](stream-baseline-vs-317201fa.gif) |
| Left (baseline) | `085d7dba33eca00f44753f8c4a5e11bd7c669f38` |
| Right (candidate) | `317201fa9c8898742efc6909155e0e3b40243e69` |
| Input | [Patjos.scot's public CC0 creek footage, 10–13 s](https://commons.wikimedia.org/wiki/File:StreamOfFlowingWater.webm), prepared with the [archived input recipe](../evidence/stream-demo/demo-media-source.md) |
| Bytes | 9,936,782 |
| SHA-256 | `d80b87b8b3a2e7b9fd94da086f32b74705da824119b2e33876e8909b31d9f6c8` |
| Playback | 512×272, 107 paired frames, 4.460 s, silent, infinite loop |
| Source comparison MP4 SHA-256 | `5f5cb2fc706fbbf10bd39748c3b4d08798f3a756aba61bd64ca9f5549c9e82fe` |

The transcode used FFmpeg 9.0.2 and retained the labels and all 107 paired
frames. RGB and PCM maximum absolute differences of zero, infinite PSNR and
SSIM of 1.0 were measured on the two original outputs.

```sh
ffmpeg -i baseline-vs-candidate.mp4 \
  -filter_complex '[0:v]scale=512:272:flags=lanczos,split[frames][palette_input];[palette_input]palettegen[palette];[frames][palette]paletteuse=dither=bayer:bayer_scale=4[gif]' \
  -map '[gif]' -map_metadata -1 -map_chapters -1 -an -loop 0 \
  -fps_mode passthrough stream-baseline-vs-317201fa.gif
```

## Candidate `80d6b6fc`

The earlier `stream-baseline-vs-pr.gif` shows baseline `085d7dba` on the left and
candidate `80d6b6fc` on the right. Its accuracy evidence is under
[`../evidence/`](../evidence/).

| Item | Value |
| --- | --- |
| File | `stream-baseline-vs-pr.gif` |
| Bytes | 9,861,406 |
| SHA-256 | `78bba61543bc75cbb46a619f70b4ef9cede4d3e9aedc8700a99d4fe029792dbe` |
| Geometry | 512x292; each scene 256x256 under a 36-pixel label strip |
| Frames / duration | 107 frames (every paired frame) / 4.460 s, 24/1 nominal |
| Playback | infinite loop; no audio track |
| Source MP4 | `stream-baseline-vs-pr.mp4`, 6,823,142 bytes, SHA-256 `92221fca6c878bb121f28bc228d59cf793e53413d1ee0992e2a0eb0a6cab6d61` (not published) |
| Source frames | the two original 768x768, 107-frame outputs of the CC0 creek excerpt in `../evidence/stream-demo/`, byte-identical |
| Transcode | `stream-gif.sh`: FFmpeg 4.4.2, DejaVu Sans, crops the accepted MP4's 48-pixel label strip, Lanczos-scales each scene to 256x256, redraws the `Baseline` / `PR` labels, one shared 256-color palette with Bayer dither 4, keeps all 107 frames, strips metadata |

GIF frame delays have 10 ms granularity; the recorded maximum timestamp rounding
difference from the accepted MP4 is 5 ms, and both views always show the same
paired frame. The GIF is presentation-only: every RGB, PSNR, SSIM and PCM value
in `../evidence/` was measured on the original decoded outputs, never on this
file.

Rebuild it from the two-arm outputs:

```bash
# From the paired outputs: comparison MP4 first, then the GIF.
bash ../evidence/stream-demo/stream-comparison.sh baseline.mp4 candidate.mp4 stream-baseline-vs-pr.mp4
bash stream-gif.sh stream-baseline-vs-pr.mp4 stream-baseline-vs-pr.gif
```

The paired outputs and the trimmed inputs are not published here; rebuild them
with `../evidence/stream-demo/stream-inputs.sh` and send the same request to both
arms as documented in
[`../evidence/stream-demo/README.md#reproduction`](../evidence/stream-demo/README.md#reproduction).
