# 0.18.2 附录 A 实测与勘误

日期：2026-12-05（Asia/Shanghai）。只更新附录 A 和与之相关的来源、说明及清单；第 1–18 章、引言、配套实验实现、图片和冻结报告保持不变。

## 单次 OpenAI 调用

| 项目 | 实际观察 |
| --- | --- |
| SDK | OpenAI Python SDK 2.24.0 |
| 端点 | `POST https://api.openai.com/v1/responses` |
| 请求和模型 | 文本 `Reply with exactly OK.`；请求 `gpt-5-nano`，响应快照 `gpt-5-nano-2025-08-07` |
| 请求约束 | 1 次请求，无自动重试；客户端超时 30 秒；`max_output_tokens=128`、`store=False` |
| 结果 | HTTP 200；状态 `completed`；去掉首尾空白后的文本为 `OK` |
| API 用量 | 输入 11、输出 122（含 64 推理 tokens）、合计 133 tokens |

仅保留以上脱敏摘要。不保存密钥、认证头、请求标识或原始响应。结果仅支持该次、该配置下的短文本调用，不验证 DeepSeek、工具调用、模型质量、其他项目的权限、费用或 TypeScript 编译器。附录离线实验和此次实测分开，运行离线入口不会发请求。

DeepSeek「首次调用 API」脚注从返回 404 的旧地址改到[官方中文入口](https://api-docs.deepseek.com/zh-cn/)。[附录来源台账](../sources/appendix-a-sources.md)记录官方文档和核对范围。

## 历史

改动前的全文由 `book-v0.18.1` 保留（提交 `724c94c9e2518a67acf680fe5c992727f4f0dfcd`）。不移动旧标签或覆盖[附录首版记录](appendix-a-v1.0.md)及 [RC1 固定报告](../../appendix_a/reports/reference-rc1/manifest.json)。
