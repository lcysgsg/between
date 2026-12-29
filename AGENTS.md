# Between 仓库协作说明

- 首先读 README.md、docs/origin-and-handoff.md、docs/roadmap.md、docs/analysis-protocol.md 及与当前任务相关的文件与 Issues，尊重既有决定；项目处于 M0 时不要擅自扩大到复杂产品研发。
- 不提交或要求上传私人聊天原文、截图、身份线索、密钥、未授权材料。案例默认原创合成、draft；专家未真实评审不得标记 reviewed。不得把 AI 生成意见描述为真实专家审核。
- 提案必须区分观察事实、合理假设、不确定性、用户与他人的边界；不以操纵、提升好感度或无条件迎合为目标。
- 新用例以 cases/schema.json 为基础，保持 ID 稳定，明确 must/avoid 与合理的多种行为，运行 `python3 scripts/validate_cases.py`；结构校验不能替代人审和模型验证。
- 通过最小必要变更推进工作。修改文档、用例或提示词应记录理由、版本及验证结果；不虚构完成状态、研究引用或性能指标。
- Issues 记录待办及分歧；合并前确认公开仓库中没有私人或可识别内容。技术栈、模型选择和许可证尚未冻结。
