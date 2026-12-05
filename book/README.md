# 《深入浅出 AI Agent》书稿

> 从大模型原理到手写 Coding Agent

这不是一本“框架 API 百科”，也不是把 Prompt、RAG、MCP、Multi-Agent 等流行词依次解释一遍。全书围绕一个持续演进的工程问题展开：**怎样把一个只负责生成下一个 Token 的模型，逐步构造成能理解任务、使用工具、修改环境、检查结果并持续工作的 Agent？**

书稿沿用参考项目 `bojieli/ai-agent-book` 的核心组织方式：先建立概念边界，再解释系统结构，通过可运行实验观察真实行为，最后讨论失败模式与工程取舍。章节顺序与参考项目保持高度对应，同时补充 2026 年已经成为主流的 Coding Agent、Harness Engineering、Claude Code、Codex、Agent SDK、MCP、Skills、上下文压缩与安全隔离等内容。

## 目标读者

- 会写一点 Python，希望系统理解 LLM 与 Agent 的开发者；
- 已经使用 ChatGPT、Claude、Claude Code 或 Codex，但想知道它们为什么有效、何时失效的人；
- 用过 LangChain、LangGraph、CrewAI，却希望摆脱“只会调用框架 API”的工程师；
- 准备把 Agent 从演示原型推进到可评估、可观测、可部署系统的团队。

## 每章固定结构

1. 一个真实问题或反直觉现象；
2. 概念边界与最小心智模型；
3. 架构图和执行流程；
4. 从零实现的最小实验；
5. 主流框架或产品中的对应实现；
6. 失败案例、成本和安全边界；
7. 小结、练习与思考题。

## 已发布阅读顺序

1. [全书介绍](./introduction.md)
2. [第 1 章：大模型入门——从 Token 到 Transformer](./chapter1.md)
3. [第 2 章：大模型的训练、对齐与推理](./chapter2.md)
4. [第 3 章：AI Agent——从一次生成到闭环执行](./chapter3.md)
5. [第 4 章：Harness Engineering](./chapter4.md)
6. [第 5 章：上下文工程——Agent 真正看到的世界](./chapter5.md)
7. [第 6 章：长任务中的上下文架构](./chapter6.md)
8. [第 7 章：记忆——不是把聊天记录全部塞回去](./chapter7.md)
9. [第 8 章：RAG 与知识库——让 Agent 先查证，再回答](./chapter8.md)
10. [第 9 章：工具调用与 MCP——从“模型想做”到“系统真的做了”](./chapter9.md)
11. [第 10 章：大规模工具集与异步任务](./chapter10.md)
12. [第 11 章：Coding Agent——代码库就是它的环境](./chapter11.md)
13. [第 12 章：手写一个 Mini Coding Agent](./chapter12.md)
14. [第 13 章：Agent 评估——答案正确还不够](./chapter13.md)
15. [第 14 章：Benchmark、Tracing 与生产诊断](./chapter14.md)
16. [第 15 章：Agent 的后训练——什么时候 Prompt 已经不够](./chapter15.md)
17. [第 16 章：从失败中学习——持续改进系统](./chapter16.md)
18. [第 17 章：多模态与实时 Agent](./chapter17.md)
19. [第 18 章：Multi-Agent 与最终系统——不是 Agent 越多越好](./chapter18.md)
20. [附录 A：Python、TypeScript 与模型 API 快速准备](./appendix-a.md)

每章均附配套实验与参考答案。附录 A 帮助准备 Python、TypeScript 和模型 API 环境。

## 阅读路径

全书分为六部分，十八章。详细目录见 [OUTLINE.md](./OUTLINE.md)。

- 第一部分：先理解模型，再理解 Agent；
- 第二部分：上下文、记忆与知识；
- 第三部分：工具、MCP 与 Coding Agent；
- 第四部分：评估、可观测与模型选择；
- 第五部分：训练、反馈与持续进化；
- 第六部分：多模态、Multi-Agent 与生产系统。

## 书稿状态

[阅读路线](READING_PATHS.md)从附录 A 的离线实验开始，也可按学习目标选择章节。[0.18.2 版本记录](./versions/book-v0.18.2.md)补充了附录 A 的 OpenAI 实测与链接勘误。

简体中文第 1–18 章及附录 A 已发布。[全书 0.18.0](./versions/book-v0.18.0.md)记录首次完整发布。[章节版本记录](./versions/CHAPTER_VERSIONS.md)提供旧稿、图示与实验的恢复入口。下表第 1–14 章的图表和测试数对应各章最初的发布基线。

| 文件 | 状态 | 说明 |
| --- | --- | --- |
| [introduction.md](./introduction.md) | 初稿 | 写作动机、核心主线和实验方法 |
| [chapter1.md](./chapter1.md) | editorial-v1 | 修正总览图数值、Softmax 表示和选中项；原图保留；6 张技术 SVG + 1 张主信息图，5 个实验 |
| [chapter2.md](./chapter2.md) | editorial-v1 | 统一 float 验收类型，产品观察归入进阶；保留 7 个实验和真实微型训练曲线 |
| [chapter3.md](./chapter3.md) | editorial-v1 | 保留全部闭环实验，收束重复生产清单，以四个问题衔接第四章 |
| [chapter4.md](./chapter4.md) | editorial-v1 | 审批中断与恢复开场；原有 8 图、5 组实验、15 题及 3 道扩展实验保留 |
| [chapter5.md](./chapter5.md) | editorial-v1 | 小输入例子先行，完整实验合同后移；明确优先级的教学范围；63 项测试 |
| [chapter6.md](./chapter6.md) | editorial-v1 | 四项交接卡先行，七类状态后移，字段合同归入进阶；143 项测试 |
| [chapter7.md](./chapter7.md) | Review 通过稿 | 约 2.6 万有效中文字符、7 张图、5 组无 API Key 实验、14 道分层练习与 65 项测试 |
| [chapter8.md](./chapter8.md) | v1.4 | 片段引句标注、重排后资格与父摘要回查；真实请求入口；生产清单独立；71 项测试，20 个规范案例、14 题、8 张在用 SVG + 1 张主图，旧图保留 |
| [chapter9.md](./chapter9.md) | editorial-v1 | 22 个 FAQ 移至配套材料；保留 8 张手绘图、21 个规范 Case、14 题与 47 项测试；协议冻结点不变 |
| [chapter10.md](./chapter10.md) | v1.1 | 大规模工具发现与按需加载、有限并发、可恢复持久作业、租约、取消、超时和幂等；完整 quickstart、6 张原创图、5 组实验、14 题与 42 项测试 |
| [chapter11.md](./chapter11.md) | v1.0 | Coding Agent 仓库调查、补丁、红灯门禁、验证、项目指令和恢复；7 幅图、5 组实验、14 题与 26 项测试 |
| [chapter12.md](./chapter12.md) | v1.0 | 手写 Loop、工具合同、审批恢复、Verifier、Trace 与框架适配；7 幅图、5 组实验、14 题与 210 项测试 |
| [chapter13.md](./chapter13.md) | v1.0 | 12 个任务、120 条 Trial、多评分器、统计区间、Judge 校准与三态发布门禁；7 幅图、14 题与 38 项测试 |
| [chapter14.md](./chapter14.md) | v1.0 | Benchmark Card、72 条教学 Trace、采样、隐私、切片、反证与消融诊断；7 幅图、14 题与 69 项测试 |
| [chapter15.md](./chapter15.md) | v1.0 | 干预路由、轨迹数据、有限动作 SFT/DPO、奖励投机与门禁；7 图、13 题 |
| [chapter16.md](./chapter16.md) | v1.0 | 失败回放、证据失效、记忆/Skill/规则干预、验证与回滚；7 图 |
| [chapter17.md](./chapter17.md) | v1.0 | 媒体证据、实时事件、取消与执行边界；7 图 |
| [chapter18.md](./chapter18.md) | v1.0 | 有界协作、子树预算、单写者与最终验收；7 图、20 案、13 题 |
| [appendix-a.md](./appendix-a.md) | v1.0 | Python、TypeScript 与模型 API 准备；4 图、9 题 |
| [sources/chapter1-sources.md](./sources/chapter1-sources.md) | 已建立 | 第 1 章资料台账与更新策略 |
| [sources/chapter2-sources.md](./sources/chapter2-sources.md) | 已建立 | 作者资料页级映射、论文、官方文档、书籍与前沿信息核对台账 |
| [sources/chapter3-sources.md](./sources/chapter3-sources.md) | 已建立 | Agent 经典论文、OpenAI/Anthropic/LangChain 官方文档与出版前复核清单 |
| [sources/chapter4-sources.md](./sources/chapter4-sources.md) | 已建立 | Harness、权限、沙箱、检查点、Claude Code 与 Codex 的官方资料台账 |
| [sources/chapter7-sources.md](./sources/chapter7-sources.md) | 已建立 | Memory 研究、评估与 LangGraph、Claude Code、OpenAI Agents SDK、Codex 官方事实台账 |
| [sources/chapter8-sources.md](./sources/chapter8-sources.md) | 已建立 | RAG 原始研究、检索算法、LangChain/LangGraph、OpenAI、Anthropic 与 Ragas 官方资料台账 |
| [sources/chapter9-sources.md](./sources/chapter9-sources.md) | 已建立 | MCP 2026-07-28 规范、官方 Python SDK、Provider Tool Use 与本地工程证据台账 |
| [sources/chapter10-sources.md](./sources/chapter10-sources.md) | 已建立 | 工具搜索、异步任务、幂等、取消、持久化与官方产品边界台账 |
| [sources/chapter11-sources.md](./sources/chapter11-sources.md) | 已建立 | Coding Agent、Codex、Claude Code、项目指令、Skills、Hooks 与恢复边界台账 |
| [sources/chapter12-sources.md](./sources/chapter12-sources.md) | 已建立 | Agent Loop、Pi、LangGraph、Agents SDK、执行隔离与框架责任台账 |
| [sources/chapter13-sources.md](./sources/chapter13-sources.md) | 已建立 | Agent Evals、pass@k、pass^k、LLM Judge 与评估平台台账 |
| [sources/chapter14-sources.md](./sources/chapter14-sources.md) | 已建立 | Benchmark、OpenTelemetry、Langfuse、Agents SDK Tracing 与 SRE 资料台账 |
| [reviews/chapter4-review.md](./reviews/chapter4-review.md) | 已完成 | 普通读者与 AI 工程专家双视角问题清单、修订记录和证据边界 |
| [reviews/chapter7-review-codex.md](./reviews/chapter7-review-codex.md) | 已完成 | 读者、AI Agent 专家、实验与资料时效四视角 Review 及修订证据 |
| [reviews/chapter8-review-codex.md](./reviews/chapter8-review-codex.md) | 已完成 | 读者、AI 专家、工程证据与资料时效四视角 Review，包含发现处置与报告哈希 |
| [reviews/chapter9-review-codex-v2.md](./reviews/chapter9-review-codex-v2.md) | 已完成 | v1.0.2 复审：修正协议时序与边界图，落实 Output Schema 门禁，统一证据口径；没有未处理的 P0 或 P1 |
| [reviews/chapter9-review-codex.md](./reviews/chapter9-review-codex.md) | 历史版本 | v1.0 首轮 Review，保留用于版本比较 |
| [reviews/chapter10-review-v1.1.md](./reviews/chapter10-review-v1.1.md) | 已完成 | v1.1 复审：修复晚到重试的恢复语义，补齐完整 quickstart、状态表、图示限定与专项回归测试 |
| [reviews/chapter10-review-codex.md](./reviews/chapter10-review-codex.md) | 已完成 | 读者、工程与事实边界自审；记录候选门禁、保留限制和正式发布复核 |
| [reviews/chapter11-review-rc2.md](./reviews/chapter11-review-rc2.md) | 已完成 | v1.0-rc2 修订复核、26 项测试与产品证据边界 |
| [reviews/chapter12-review-codex-v1.0-rc1.md](./reviews/chapter12-review-codex-v1.0-rc1.md) | 已完成 | 读者与 Agent 工程视角 Review，保留真实模型和容器隔离限制 |
| [reviews/chapter13-review-codex-v1.0-rc2.md](./reviews/chapter13-review-codex-v1.0-rc2.md) | 已完成 | 评估专家复审、Schema 与统计门禁修订记录 |
| [reviews/chapter14-review-codex-v1.0-rc2.md](./reviews/chapter14-review-codex-v1.0-rc2.md) | 已完成 | Benchmark、Tracing 与生产诊断精修复核 |
| [WRITING_GUIDE.md](./WRITING_GUIDE.md) | 已建立 | 后续章节的篇幅、图表、实验和失败案例标准 |

本目录中的插图均为本书重新绘制或生成的 SVG/PNG，便于后续导出 PDF、EPUB 和网页版本；用户提供的旧资料只作为知识线索和结构素材，不直接复用原图或原文。

## 2026-09-27 发布说明

第 11–14 章已经进入公开 manifest、站点导航和逐章实验表。正式版本分别冻结在 `book-chapter11-v1.0`、`book-chapter12-v1.0`、`book-chapter13-v1.0` 与 `book-chapter14-v1.0`；rc1/rc2 记录继续保留，便于核对候选到正式版的变化。此处保留当次发布历史；第 15–18 章与附录 A 已在 2026-10-05 纳入公开清单。

后续核心章节的篇幅、插图、实验和失败案例密度统一遵守 [WRITING_GUIDE.md](./WRITING_GUIDE.md)。
