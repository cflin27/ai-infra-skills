# 昇腾推理与工程实践 · RFC 归档

这 18 篇设计文档围绕三个开源项目展开。每篇从一个具体用例出发，配合对照图、时序图或测试数据说明方案的适用条件、实现和风险。附录列出了对应版本的代码与测试入口。

- 想在昇腾上运行图像生成服务，可以从 [Cache-DiT 单卡 Ray 服务](cache-dit/1474.md) 开始，再看量化和多卡启动。
- 想知道局部重绘有没有保留原图约束，可以对照[湖面上的红船和岸边的房屋](cache-dit/1530.md)，分别观察控制强度与缓存命中的影响。
- 排查 MiniMax-H3 参考编码耗时，先区分照片、视频和音频。单帧卷积裁剪只对满足零填充条件的图像路径生效，视频分块和音频预处理有各自的约束。
- 维护双语站点，可以从 [MindIE-SD 的语言切换反例](mindie-sd/1081.md) 看起，再对照发布时序图检查线上版本。

2026 年 12 月 15 日新增 Cache-DiT #1530，其余条目保留 12 月 14 日归档时的状态。9 篇对应已合入的 PR，9 篇对应待合入的 PR。文中的 Approved、Reviewing 和 Draft 记录代码 PR 的状态。后续进展见各项目的 PR 页面。

## 按设计问题查阅

各篇第 3.1.1 节从一个具体问题展开，图下说明设计取舍，并链接到对应版本的源码或使用指南。

| 设计视角 | 可直接查看的例子 |
| --- | --- |
| 类与对象关系 | [#11004 音频 VAE 的权重由谁搬运](vllm-omni/11004%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) <br> [#9280 从空间块到时间窗计划](vllm-omni/9280%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) <br> [#1475 共享权重的选层规则](cache-dit/1475.md#design-context) <br> [#1503 用层名关联转换前后的对象](cache-dit/1503.md#design-context) |
| 组件边界 | [#1474 Ray 单卡推理的进程边界](cache-dit/1474.md#design-context) <br> [#1502 模型配置和采样参数分开传递](cache-dit/1502.md#design-context) <br> [#1081 预览和发布共用一套站点检查](mindie-sd/1081.md#design-context) |
| 线程与进程协作 | [#11005 两段音频共用一个后台线程](vllm-omni/11005%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) <br> [#1499 第二个进程启动失败时](cache-dit/1499.md#design-context) <br> [#11003 一张卡取块失败，全组如何回退](vllm-omni/11003%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) <br> [#10167 跨过时间片，任务编号仍然连续](vllm-omni/10167%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) |
| 调用与返回 | [#1530 在 Accelerate 钩子内接入缓存](cache-dit/1530.md#design-context) <br> [#1494 一次加载，只量化一次](cache-dit/1494.md#design-context) <br> [#9494 视觉编码与权重搬运分工](vllm-omni/9494%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) <br> [#9468 逐帧归一化如何保持帧序](vllm-omni/9468%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) <br> [#9467 卷积权重切片的复用范围](vllm-omni/9467%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) <br> [#11205 跳过空间填充前的两次检查](vllm-omni/11205%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md#design-context) <br> [#1504 参考图编辑中的前缀复用](cache-dit/1504.md#design-context) |

## Cache-DiT · 推理服务、量化与应用

| 上游 PR | 设计文档 |
| --- | --- |
| [#1474](https://github.com/vipshop/cache-dit/pull/1474) | [单卡昇腾上的 Ray 离线推理与 HTTP 服务](cache-dit/1474.md) |
| [#1494](https://github.com/vipshop/cache-dit/pull/1494) | [单卡 Ray 服务的 W8A8 在线量化](cache-dit/1494.md) |
| [#1499](https://github.com/vipshop/cache-dit/pull/1499) | [昇腾单机多卡生成的本地进程启动器](cache-dit/1499.md) |
| [#1502](https://github.com/vipshop/cache-dit/pull/1502) | [ComfyUI 单卡昇腾 Ray 工作流](cache-dit/1502.md) |
| [#1475](https://github.com/vipshop/cache-dit/pull/1475) | [MindIE-SD 动态 INT8 量化与选层](cache-dit/1475.md) |
| [#1503](https://github.com/vipshop/cache-dit/pull/1503) | [MindIE-SD W8A8 的逐层输出误差诊断](cache-dit/1503.md) |
| [#1504](https://github.com/vipshop/cache-dit/pull/1504) | [Qwen-Image 2.1 单卡昇腾生成与参考图编辑指南设计](cache-dit/1504.md) |
| [#1530](https://github.com/vipshop/cache-dit/pull/1530) | [Qwen-Image 局部重绘的 ControlNet 缓存兼容性修复](cache-dit/1530.md) |

## vLLM-Omni · MiniMax-H3 编解码优化

| 上游 PR | 设计文档 |
| --- | --- |
| [#9467](https://github.com/vllm-project/vllm-omni/pull/9467) | [MiniMax-H3 单帧因果 Conv3D 的时间核裁剪（待合入）](vllm-omni/9467%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |
| [#9468](https://github.com/vllm-project/vllm-omni/pull/9468) | [MiniMax-H3 参考编码的 GroupNorm 与 SiLU 融合（待合入）](vllm-omni/9468%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |
| [#11205](https://github.com/vllm-project/vllm-omni/pull/11205) | [MiniMax-H3 视频下采样的零宽空间填充消除（待合入）](vllm-omni/11205%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |
| [#10167](https://github.com/vllm-project/vllm-omni/pull/10167) | [MiniMax-H3 视频编码的跨时间片分块负载均衡（待合入）](vllm-omni/10167%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |
| [#11003](https://github.com/vllm-project/vllm-omni/pull/11003) | [MiniMax-H3 参考视频按进程流式上传空间分块（待合入）](vllm-omni/11003%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |
| [#9494](https://github.com/vllm-project/vllm-omni/pull/9494) | [MiniMax-H3 参考媒体编码的视觉 VAE 分阶段驻留（待合入）](vllm-omni/9494%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |
| [#11004](https://github.com/vllm-project/vllm-omni/pull/11004) | [MiniMax-H3 音频 VAE 的安全分组与按需加载（待合入）](vllm-omni/11004%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |
| [#11005](https://github.com/vllm-project/vllm-omni/pull/11005) | [MiniMax-H3 参考音频预处理与视觉编码并行（待合入）](vllm-omni/11005%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |
| [#9280](https://github.com/vllm-project/vllm-omni/pull/9280) | [MiniMax-H3 视频解码的几何感知时间窗调度（待合入）](vllm-omni/9280%EF%BC%88%E5%BE%85%E5%90%88%E5%85%A5%EF%BC%89.md) |

## MindIE-SD · 双语文档构建与发布

| 上游 PR | 设计文档 |
| --- | --- |
| [#1081](https://gitcode.com/Ascend/MindIE-SD/pull/1081) | [MindIE-SD 双语网站构建校验与 Read the Docs 自动发布](mindie-sd/1081.md) |

[MindIE-SD #1113](https://gitcode.com/Ascend/MindIE-SD/pull/1113) 的变量绑定修复与实际发布记录见 [#1081 第 3.3.1 节](mindie-sd/1081.md#publish-follow-up)。

## 如何复核实验

1. 先核对文章开头的 PR HEAD，再查正文标明的实测版本。历史结果只适用于相应版本、设备和输入。复现示例中的模型、路径和设备参数需要按实际环境填写。
2. 对比耗时前确认计时范围。编码阶段的加速比不能直接用于端到端请求，各项优化的收益也不能直接相加。
3. 图片与视频抽帧方便观察局部差异。精度结论以原始输出的哈希、数值指标和测试条件为准。流程图与时序图用于解释实现。

[样本指纹与测量摘录](assets/sources.json) 按 PR 编号整理，记录原始样本的指纹和部分测量值。[归档清单](manifest.json) 列出各篇文档的上游版本以及本目录中除清单自身外各文件的 SHA-256。图版经历了拼接或缩放，其指纹与原始样本不同。
