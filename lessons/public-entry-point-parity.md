# Public Entry Point Parity

An accelerator option can be implemented correctly for one entry point while
leaving out a peer entry point that users expect to share it. A vendor algorithm
name can also make sense inside an adapter while leaving users to choose a
backend that the public configuration could derive.

Map each public entry point to its default route, opt-in route, explicit
overrides and intentional rejections before reviewing the implementation.
Exercise a real target path with a minimal request and prove the actual
executor or backend. Copy the shortest tested invocation into the help,
documentation, examples and repository skills that cover it.

Cache-DiT's Ascend serving review requested working offline generation on
the same Ray NPU path, as well as updating the generation CLI skill. Its
quantization review requested a device-scoped public name and automatic
selection of the compatible backend. When those changes touched the same
generation entry point, integrating both required validating the two routes on
the updated base.

- [Serving review](https://github.com/vipshop/cache-dit/pull/1474#pullrequestreview-6215478167)
- [Quantization routing feedback](https://github.com/vipshop/cache-dit/pull/1475#issuecomment-7470241477)
- [PR maintenance workflow](../skills/open-pr-maintenance/references/review-loop.md)
