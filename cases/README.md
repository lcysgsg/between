# 案例库 v0.1

首批 18 条用例为**原创合成案例**，不是私人聊天记录，不代表真实专家的标注。当前全部属于 dev / draft，供讨论和提示词开发，不能用于宣传准确率。JSONL 每行一个对象，ID 不重复，具体字段见 schema.json。

- `observations`：可从输入直接确认的事实。
- `hypotheses`：合理但非唯一的解释。
  - [研究 04](dev-inference.jsonl)用 B-039 至 B-050 六组原创合成对照检验推断范围（2026-12-29，v1，dev / draft）。编号衔接 [#6](https://github.com/lcysgsg/between/pull/6) 和 [#7](https://github.com/lcysgsg/between/pull/7)。[分卷试评](../eval/inference-04/README.md)同时检查多猜、漏读和应当保持的判断。
- `must` / `avoid`：候选输出的评审判定点（草案）。
- `acceptable_actions`：可接受的行动方向，不是唯一正确句子。
- `contrast_group`：相同/相似措辞的对照组，在划分数据时整组保留。
- `status`：无真实独立人类评审不得标 reviewed。

先用这些案例评估模型是否会过度猜测、机械共情、忘记双方边界、没必要地改写正常表达。之后增加新用例，真实材料须满足授权和隐私治理条件。

运行：`python3 scripts/validate_cases.py`。
