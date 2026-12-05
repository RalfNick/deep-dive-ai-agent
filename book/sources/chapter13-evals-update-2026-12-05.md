# 第 13 章评估工具更新

核对日期为 2026-12-05。[初版来源台账](chapter13-sources.md)保留 2026-09-24 的核对记录。

- OpenAI 确认旧 Evals API 和 Dashboard 于 2026-11-30 关闭，迁移示例将旧用例与评分规则映射为 Promptfoo 测试和断言。[迁移指南](https://developers.openai.com/api/docs/guides/evals)
- 现行 Agent 工作流指南从 Agents SDK Trace 中定位单次失败，再把它转成可重复的回归用例。[工作流评估](https://developers.openai.com/api/docs/guides/agent-evals) · [Promptfoo 入门](https://developers.openai.com/api/docs/guides/promptfoo-codex)
- τ-bench 将 pass^k 定义为 k 次独立同分布试验均成功的概率，报告在任务层面汇总。该章的固定策略和固定种子用来说明估计形式与门禁语义。[τ-bench 论文](https://arxiv.org/html/2406.12045v1)
