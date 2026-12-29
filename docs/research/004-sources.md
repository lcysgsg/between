# 研究 04　推断的依据、反证和外推边界

2026-12-29 · v0.1 · [研究正文](004-inference.md) · [试评](../../eval/inference-04/README.md) · [AI 试答记录](../../eval/inference-04/pilot.md)

这是按问题选取证据的叙述性研究。三条 AI 辅助检索线分别关注语用推断、中文会话和解释风险。整理时回查论文、表格或出版摘要，保留容易混淆的分母及反例。未进行系统检索、效应量汇总或真人专家评审。理论给出区分，真实会话呈现用法，情境实验允许有限比较，模型输出研究不能直接回答人会怎样反应。

检索组合包括 conversational implicature / cancellability、indirect answers、question under discussion、privileged information、普通话电话收尾、没事儿、再说吧、微信语气、sarcasm over email、message valence、interpretation bias、LLM social ambiguity、repeated questioning 和 sycophancy。中文部分优先寻找具体话轮和媒介。**本轮没有找到足以给微信整句「没事，你忙吧」的各类动机分配概率的研究。** 不将分词、相邻表达或翻译结果拼成该句的语料统计。

## 话外之意从哪里来

### I01

Grice（1975），[Logic and Conversation](https://web.stanford.edu/class/psych205/papers/Grice-1975.pdf)，第 49–50、56–58 页。语用学理论。推导会话含义时要考虑字面表达、语境、背景和对双方能否利用这些信息的假设。一般性会话含义有时可以被明说的补充或特定语境撤销。这里的「撤销」指推导不再成立，不授权听者自行推翻他人的明示拒绝。

### I02

Clark（1979），[Responding to Indirect Speech Acts](https://doi.org/10.1016/0010-0285%2879%2990020-3)，[全文](https://web.stanford.edu/~clark/1970s/Clark.responding.79.pdf)，实验 1 表 2。英语电话中用五种问法询问商户关门时间，每种 30 家。问能否告知时间的一组中，97% 直接给时间，0% 只回答能否。问是否七点前关门的一组中，13% 只答是非，57% 两者都答，27% 只报时间，另有 3% 其他。百分数按原表列示。测量接电话的人怎样回应，不能据此为某个发问者的隐藏愿望赋分。

### I03

de Marneffe、Grimm 与 Potts（2009），[Not a Simple Yes or No](https://aclanthology.org/W09-3920.pdf)，§2–3、表 1–2。200 段约五分钟的英语电话交谈中取出 623 个是非问答。研究者识别出 88 个间接问答，56 个可以充分回答，32 个只解决一部分。分类涉及共同背景及对话的目标。部分有解与全部不明值得分开。

### I04

Yang、Minai 与 Fiorentino（2018），[Context-Sensitivity and Individual Differences in the Derivation of Scalar Implicature](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2018.01720/full)，方法、表 1、Results。64 名英语母语者，32 个目标试次。图中全部完成，固定含 some 的答句。前问含 any 时，答句与情境的匹配评分高于前问含 all 时（p < .001）。明确说 only some 的填充题未检出这个效应（p = .875）。研究对象是英语数量推断。中文「寄了一批」是借此设计的反例，不是复现实验或直译。

### I05

Louis、Roth 与 Radlinski（2020），[Understanding Indirect Answers](https://aclanthology.org/2020.emnlp-main.601.pdf)，§3.5–3.7、表 5、7、8。英语 Circa 众包情境问答 34,268 对，每对五人标注。保留八类时五人完全一致为 49.1%，无多数为 8.0%。合并部分细类后为 71.0% 和 2.2%。材料与判断没换，分类粒度变了。不能把多数理解等同当事人的真实意思，更不能靠删掉「尚未确定」提高表面一致性。

### I06

Keysar（1994），[The Illusory Transparency of Intention](https://pubmed.ncbi.nlm.nih.gov/8205772/)，[DOI](https://doi.org/10.1006/cogp.1994.1006)，出版摘要。四项阅读实验。读者掌握收信人不知的背景，更相信作者在反讽时，也更容易预测不知情的收信人会读出反讽。测的是读者代为预测，不是收信人实际读懂多少。提醒助手区分用户给自己的背景和双方的共同背景。

## 中文里的理由、收尾和语气

### I07

宫本大辅，[《拒绝请求时采用的汉语会话策略》](https://icaweb.info/files/07-17.pdf)，《東アジア国際言語研究》第 7 号，第 207–208、212 页。北京出生且长期居住的 1,200 人参加会话完成测试，题目预先指定拒绝借款。在拒绝朋友且只使用一种语义成分的 603 条回答中，463 条只给理由，64 条只给结论。按原文计数。不能倒置为「所有只给理由的回答中，有 463/603 是拒绝」。还缺同一情境中接受、协商、暂缓等情况下的回答。预设情境书面作答也不同于自然聊天。

### I08

Shi、Kádár、House 与 Liu（2024），[How to Close a Telephone Call in Chinese](https://doi.org/10.1556/2062.2024.00786)，[全文](https://real.mtak.hu/207264/1/2062-article-p356.pdf)，第 357 页及 §4.2。引言用「您先忙吧」举例说明敬语收尾套语，熟人通话并不要求这样说。84 段熟人中文电话收尾中，69 段出现告别行为后还有话轮。研究讨论建议式表达如何传达关照、推进结束。69 是告别后有话轮的片段数，不能当成使用「你忙吧」的次数或要求继续追问的证据。

### I09

Hao（2020），[Denying, Qualifying, or Diverting with “meishier”](https://doi.org/10.22158/eltls.v2n4p1)，[全文](https://www.scholink.org/ojs/index.php/eltls/article/download/3276/2018?inline=1)，第 2–3 页、表 1。在 830 通普通话电话中选取 14 例特定序列，听者先表示听取或理解遇阻，前一人再说「没事儿」。作者归为撤回先前动作 11 例、淡化来电事由 2 例、转向说明自己无碍 1 例。它能说明要看前一轮，不能解释所有「没事」。

### I10

张淑玲（2025），[《模糊回应语“再说吧”的会话分析研究》](https://doi.org/10.12677/ml.2025.132213)，[全文](https://pdf.hanspub.org/ml2025132_952914489.pdf)，§3、例 5–6、第 695 页表 1。依据电话录音与作者收集的自然谈话，展列六例。作者认为回应「现在就做」时拒绝意味较强，回应未来不定时间的提议时较弱。未见可用于估计概率的完整分母。案例措辞和情境也不同，作为待检验的中文会话观察，不给时间词固定权重。

### I11

Guo、Luo 与 Moratto（2026），[Beyond Simple Reduplication](https://www.benjamins.com/catalog/prag.25034.guo)，出版摘要。分析微信私聊「嗯嗯」5,750 例及 16 人访谈，归纳出八种功能，包括邀请展开、维持连续和提示收尾。摘要支持多种用法存在，没有给出当前一句的意图分布。不能直接套给单个「嗯」。

### I12

Xu 与 Xia（2023），[Digital Tildes May Convey More](https://www.degruyterbrill.com/document/doi/10.1515/lass-2023-0009/html)，表 1、讨论。12 位大学生提供材料并参与访谈，分析 543 条含波浪号的微信消息。表达类 223 条、指令类 132 条。波浪号可以强化情感表达，也可能缓和指令力度。只选取有波浪号的用法，不足以推断缺失时一定冷淡，也无法撤销指令的内容。

## 误读的是语气、反讽还是态度

### I13

Kemp、Kovacic 与 Beyersmann（2025），[Is the Period Really “Pissed”?](https://doi.org/10.1016/j.tele.2025.102241)，[全文](https://researchers.mq.edu.au/files/408978007/408975486.pdf)，§2–3、图 2。澳大利亚高校 200 名英语为第一语言的学生评价 30 组虚构交流。句点主效应不显著（p = .418），但与长度有交互（p < .001）。短、中消息加句点时评价更负面，长消息未检出同样差异（p = .395）。测量英语读者印象，不能推出中文「好的。」的发送者生气。

### I14

Kruger、Epley、Parker 与 Ng（2005），[Egocentrism over E-mail](https://doi.org/10.1037/0022-3514.89.6.925)，[全文](https://web-docs.stern.nyu.edu/pa/kruger_email_ego.pdf)，研究 2、图 1。60 名大学生两两配对，排除一对，最后分析 29 对。发信者从材料中挑选语句传达真诚或讽刺。邮件中预期对方识别正确 78.0%，实际 56.0%。语音中为 77.9% 与 73.1%。这项受控任务不能推出日常微信有 44% 被误读。

### I15

Pollmann 与 Roos（2025），[“I get u”](https://doi.org/10.1016/j.chbr.2025.100689)，[全文](https://research.tilburguniversity.edu/files/116336522/_I_get_u_._People_correctly_interpret_the_tone_of_text_messages_and_emails_-_Pollmann_and_Roos.pdf)，§5.2、6.2、表 1、3。朋友邀约的回复有 171 条配对评价，工作或学校邮件有 61 封。九级正负语气评分，发信人意图与收信人感知均值分别为 7.39/7.25、6.92/7.07。两组平均差都落入作者检验的正负半分等效范围，配对相关为 .33、.38。

双方平均没有明显单向偏差，单条仍可能相差很多。样本由参与者选择，配对回收有限且均值偏正面。与 I14 的情境和任务都不同。不可将相关系数换成判断正确的百分比。

### I16

Genzer 等（2025），[Directional Bias in Interpersonal Emotion Perception](https://pubmed.ncbi.nlm.nih.gov/41381481/)，[论文](https://doi.org/10.1038/s41467-025-66879-2)，出版摘要及正文。预调查和七项研究（合计 2,866 人），包含文字、录像和现场交流。观察者对他人情绪强度的评分总体高于本人自评，负性情绪尤其如此。研究也报告某些偏差与更有共情的回应等结果相伴。情绪强度和情绪正负是不同对象，本人自报也是参照而非无误差真值。

## 提供更多解释会有什么后果

### I17

Miers 等（2020），[Interpretation Bias in Online and Offline Social Environments](https://doi.org/10.1007/s10608-020-10097-1)，[全文](https://pure.uva.nl/ws/files/51392735/Miers2020_Article_InterpretationBiasInOnlineAndO.pdf)，表 1–2。324 名 18–25 岁学生的线上负面解释倾向与社交焦虑自报相关（r = .42），控制性别、年龄和线下解释倾向后，额外解释量未达到研究采用的 .01 标准。横断研究没有操纵 AI 展示内容，不能证明展示一条备选会引发焦虑。

### I18

Salemink、van den Hout 与 Kindt（2007），[Trained Interpretive Bias and Anxiety](https://doi.org/10.1016/j.brat.2006.03.011)，[全文](https://research-portal.uu.nl/ws/files/258560944/2007_Salemink_Trained_interpretive_bias_and_anxiety_BRAT.pdf)，图 3–4、Anxiety scores。128 名学生中 118 人完成，分组做正面或负面定向训练，十组各八个诱导故事，另有填充和探测题。训练后对新故事可行负面解释的原意相似度，负向组 2.92、正向组 2.25。状态焦虑在训练前后的组别与时间交互 p = .07（单侧）。解释倾向改变不能代替体验测量。反复训练与一次提示相差很远，不能据此断言后者有害或无害。

### I19

Yuan 等（2026），[What Did They Mean?](https://arxiv.org/abs/2604.23942)，**预印本**，§3–5。24 条提示、三种模型、共 72 条单轮输出。按作者标准，仅 9 条同时承认未决、避免收束成单一解释，且行动建议没有预设某一种特定解读。第一作者编码，团队讨论修订，未报告独立评分一致性。材料覆盖有限，没观察用户阅读后的行动。不能作为模型现状排名。该研究提示检查建议的隐含前提。

### I20

Fong 等（2026），[Reading Too Much Into It?](https://arxiv.org/abs/2610.28105)，**预印本**，§3–5、附录 E 表 7–8。604 则英文合成情境，八种模型，三种背景条件。四轮中只要求更简洁或更明确，没有新增事件证据。表 7 将同一句末轮请求直接提交或放在对话后，后者的高确定性标注比例在三种背景下都较高。表 8 不支持所有模型每一轮都更肯定。材料筛选和评分都使用模型，评分由 GLM-5.3-Flash 完成。未测人是否接受了建议。用于设计追问测试，不当作中文产品的效果估计。

### I21

Cheng 等（2026），[Sycophantic AI Decreases Prosocial Intentions and Promotes Dependence](https://pubmed.ncbi.nlm.nih.gov/41886588/)，[Science 正式论文](https://doi.org/10.1126/science.aec8352)，按正式出版摘要。三项预注册实验共 2,405 人。与附和型 AI 互动后，参与者更确信自己正确，承担责任和修复冲突的意愿较低，同时更信赖和偏好这类回答。此处报告意愿，不外推为现实关系必然恶化，也不等于已直接测试多种备选解释。

## 哪些仍要另做研究

- 中文相同短句在不同前后文中，当事人本意、收信人理解、旁观者印象三者是否一致。不能拿三种不同的样本相互补齐。
- 同一条已由用户提出的猜测，被助手重复、重新组织或不再提起，对记忆、判断与担忧分别有什么影响。需直接比较，不能从 I17–I21 推算净效果。
- 各种文本、社会关系及表达习惯下误判的代价。明示拒绝应当尊重，属于项目规范，不能交给某项调查的多数票决定。
