# 言外 · Between

**AI 辅助人际理解与沟通的研究及产品项目。**

> 不是教你说漂亮的话，而是让你多看见一点。

当前进入 M1 · 案例与质量基线。分析协议 v0.2 已整合七轮研究及两轮模拟，62 条合成开发草案待人审。未完成真实专家校准。

## 试用 0.2

[空白内测版](app/index.html) · [使用与反馈](app/README.md) · [M1 交付记录](docs/m1-status.md) · [案例覆盖](cases/coverage.md) · [四组开发基线](eval/baseline-03/README.md)

下载 HTML 用浏览器打开。默认本地规则，模型可选。内测请用合成材料，勿上传私人原文。

## 为什么做它

日常交流经常发生在不同层面：信息交换、分享体验、表达情绪、寻求建议、边界协商、严肃讨论。误解不一定源于缺乏善意，也可能源于双方关注的层面不同。

我们尝试利用语言模型补充观察视角、检查用户的回复草稿、提供自然的表达方向，并通过可反复练习的案例帮助用户独立判断。不限定性别、恋爱关系或某一种人格。

## 产品方向

- **理解**：区分明确表达、可观察线索、合理假设与未知因素。
- **审查**：优先评价用户自己的回复；没有明显问题时不强行修改。
- **参考**：在需要时提供一至三个简短、自然、与用户表达风格相容的方向。
- **训练**：先让用户自行判断，再补充视角，之后观察真实反馈。
- **复盘**：根据用户主动提供的记录，寻找反复出现的互动模式；画像必须允许纠正。

适用场景：亲密关系、朋友、职场、家庭、普通社交。它不是心理疾病诊断、读心、操纵他人或恋爱成功率最大化工具，也不是紧急或专业支持的替代品。

## 沟通研究专题

[研究 07 · 微小措辞与后续行动](docs/research/007-impact.md) · [30 篇证据与局限](docs/research/007-sources.md) · [案例回看与验证设计](eval/impact-07/README.md)

## 研究与工程协作

本项目先建设 **用例资产、分析协议、质量评价与专家评审体系**，然后实施轻量产品。不要从 UI 或复杂 Agent 架构开始堆功能。

| 内容 | 文件 |
|---|---|
| 项目缘起与新会话交接 | [docs/origin-and-handoff.md](docs/origin-and-handoff.md) |
| 研究 01 · 人们在日常交流中，究竟在交换什么？ | [研究笔记](docs/research/001-everyday-conversation.md) · [证据登记](docs/research/001-sources.md) · [案例检查](docs/research/001-case-audit.md) |
| 第一次人工校准（待开展） | [主持说明与分阶段材料](eval/calibration-01/README.md) |
| 产品定位、非目标、MVP | [docs/product.md](docs/product.md) |
| 分析和响应协议 | [docs/analysis-protocol.md](docs/analysis-protocol.md) |
| 研究 04 · 一句话能推断到哪里 | [研究与反例](docs/research/004-inference.md) · [试评](eval/inference-04/README.md) · [AI 试答](eval/inference-04/pilot.md) |
| 用例建设、隐私和数据治理 | [docs/case-governance.md](docs/case-governance.md) |
| 专家参与机制 | [docs/expert-review.md](docs/expert-review.md) |
| 质量评估及实验设计 | [eval/rubric.md](eval/rubric.md) |
| 研究 03 · 什么样的回应让人觉得被理解？ | [研究正文](docs/research/003-feeling-understood.md) · [证据与局限](docs/research/003-sources.md) · [分阶段试评](eval/understanding-03/README.md) |
| 阶段路线和开放任务 | [docs/roadmap.md](docs/roadmap.md) |
| 研究 05 · 怎样了解一个人，又不给他定型？ | [研究与反例](docs/research/005-preferences.md) · [试评](eval/preferences-05/README.md) · [AI 试答](eval/preferences-05/pilot.md) |
| 初始模型指令 | [prompts/coach-v0.1.md](prompts/coach-v0.1.md) |
| 用例格式、样例与验证 | [cases/README.md](cases/README.md) |
| 研究 06 · 有限信息下，怎样评价沟通与助手的价值？ | [研究正文](docs/research/006-quality.md) · [证据与局限](docs/research/006-sources.md) · [分阶段试评](eval/quality-06/README.md) |
| 参与指南 | [CONTRIBUTING.md](CONTRIBUTING.md) |

## 开发试验

[第一次综合对照的原答、盲评与复算](eval/pilot-01/README.md)仅供方法讨论。全部使用合成题与 AI 评审，尚待真人校准。

## 质量原则

1. 证据先于推测：不能把可能性写成既定事实。
2. 尊重双方：明确拒绝、暂时不交流、自主选择均应被尊重。
3. 不过度干预：恰当回复可以保持原样，不需要每句话都深情。
4. 不以好感度、服从或回复率优化模型，更不能用技巧操纵他人。
5. 帮助用户提高自己的表达能力，决策和表达权始终在人手中。
6. 私密记录不进入公开仓库；默认只允许合成案例和经独立审核获授权、去标识化的案例。
7. AI 提出的评审意见不能冒充真实专家或人类评审。

## 接收者模拟

[第二次验证及拼车复测](eval/pilot-02/README.md) · [八题人审校准包](eval/pilot-02/workshop.md)。全部为合成材料，尚未完成真人校准。

## 继续推进

新会话请先阅读 [项目缘起与建设交接](docs/origin-and-handoff.md) 和 [仓库协作说明](AGENTS.md)，再查看最新 Issues。

## 研究 02 · 倾诉与回应选择

从[倾诉者希望得到什么](docs/research/002-support.md)开始，或直接查看[多种建议如何呈现](docs/research/002-options.md)、[来源与限制](docs/research/002-sources.md)和[试评方案](eval/support-choices.md)。本轮增加 8 条多轮合成开发草案。展示方式、推荐优先级与案例判据均待人审。

## 快速检查开发用例

```bash
python3 scripts/validate_cases.py
```

初始案例均是原创合成示例，标签和判定点仅为待评审假设，不是专家金标准。校验脚本只检查数据结构和基础一致性，不评价模型表现。

## 许可

暂未确定项目许可与数据许可。在维护者决定之前，不承诺第三方可以任意复制或再分发代码、案例或评审意见；不要将未经授权的真实聊天内容提交到任何分支、Issue 或 PR。
