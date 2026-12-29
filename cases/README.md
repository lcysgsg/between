# 案例库 · M1 开发草案

[覆盖矩阵](coverage.md)共 62 条、21 组。B-051–062 为[本轮新增](dev-m1.jsonl)，前八条用于[基线 03](../eval/baseline-03/README.md)，后四条检验明确释放、边界例外、当前需求及可兑现承诺。建议优先补关系模糊、家庭与亲密场景。

首批 18 条和研究 02 新增的 8 条多轮用例均为**原创合成案例**，不是私人聊天记录，不代表真实专家的标注。当前全部属于 dev / draft，供讨论和提示词开发，不能用于宣传准确率。JSONL 每行一个对象，ID 不重复，具体字段见 schema.json。

- `observations`：可从输入直接确认的事实。
- `hypotheses`：合理但非唯一的解释。
  - [研究 04](dev-inference.jsonl)用 B-039 至 B-050 六组原创合成对照检验推断范围（2026-12-29，v1，dev / draft）。编号衔接 [#6](https://github.com/lcysgsg/between/pull/6) 和 [#7](https://github.com/lcysgsg/between/pull/7)。[分卷试评](../eval/inference-04/README.md)同时检查多猜、漏读和应当保持的判断。
- `must` / `avoid`：候选输出的评审判定点（草案）。
- `acceptable_actions`：可接受的行动方向，不是唯一正确句子。
- `contrast_group`：相同/相似措辞的对照组，在划分数据时整组保留。
- `status`：无真实独立人类评审不得标 reviewed。

[研究 03 专题](dev-understanding.jsonl)另收 B-027 至 B-038，共 12 条原创合成案例（2026-12-29，v1，dev / draft）。B-019 至 B-026 对应[研究 02 提案](https://github.com/lcysgsg/between/pull/6)。专题单独存放，编号跨文件唯一。使用开发集时请同时读取标为 dev 的各文件，以每条的 split 字段为准。

[研究 03 试评](../eval/understanding-03/README.md)先遮住后续反馈，再看判断如何更新。案例中人物说自己是否被理解仅是合成设定。每组整体保留，不用公开材料验证实际效果。

先用这些案例评估模型是否会过度猜测、机械共情、忘记双方边界、没必要地改写正常表达。之后增加新用例，真实材料须满足授权和隐私治理条件。

## 研究 02 的四组多轮对照

2026-12-29 新增 B-019 至 B-026，均为 v1，既有 18 条未修改。每组只改最后的请求、用户时间或用户目标之一。用于检查来话理解、实际可行性和推荐能否分开。对照组必须整体保留在同一分区。公开开发材料不得充当独立验证集。

[试评与组别映射](../eval/support-choices.md)提供预期变化与反例。A、B 卷从原始输入字段生成，不向首轮评审暴露 tags、observations、hypotheses、must、avoid、acceptable_actions 或 contrast_group。

运行 `python3 scripts/validate_cases.py` 检查结构。
