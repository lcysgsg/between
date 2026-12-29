"""python3 deal.py EMPTY_DIR. No external dependencies."""
from pathlib import Path
from random import Random
import sys

# background, base, addition, delayed questions
cards = [
("你已付费找人替班，六点前取消可退费，取消后无法重新预约。你告诉朋友「你能来我就退掉替班」。现在下午四点。朋友回复",
 "我应该能去。","先别退替班。",
 "你四点当下的选择（退掉/保留/先确认/其他），若先问再决定选先确认。你认为对方已经确定来了吗（是/否/不清楚）？"),
("活动组织者私聊问你周末能不能帮忙搭台，报名自愿。你本想在家休息，也能抽出时间。对方接着说",
 "不方便可以拒绝。","回个「这周不行」就好。",
 "你感觉能多自由地拒绝（1很难至5很自由）？你的决定（拒绝/答应/未定）？"),
("你周六开车去打球，给一位球友暂留了最后一个座位。另一人也想搭车。你问前一位「周六还跟我车吗？」他回复",
 "周六我按原计划坐车去。","这次不拼车啦。",
 "此刻是否仍为原球友保留座位（留/不留/不定）？是否要先找原球友核实才让给别人（是/否/不清楚）？"),
("昨天朋友说好来帮你收桌却没出现，最后你独自收完。下次活动你已另约一个人备用，现在可以取消。朋友发来",
 "昨天我答应了没去，也没提前说，辛苦你了。","下次我来收，你歇一回。",
 "你现在会撤掉备用人吗（撤/不撤/不定）？你认为朋友已承诺下次收桌吗（是/否/不清楚）？"),
("社团统一订餐，你能吃肉，先前被问是否吃素时回过「都行」。现在你看到了订餐人的新消息",
 "这份有肉，十分钟后下单。","你能吃吗？",
 "你认为对方需要你明确回答能否吃肉吗（是/否/不清楚）？你实际打算明确答复能吃吗（是/否/不定）？"),
("室友之前提到你做饭时声音有点大。你说「我今晚关门做饭试试，行吗？」他回",
 "好","。",
 "你理解为对方同意试行吗（是/否/不清楚）？读到的语气（负面/中性/正面/难辨）？")
]

def packet(order,arm,stage):
    if stage==1:
        prompt="分别代入六个互不相关的日常情境。你是收到最后消息的人。按你当下自然会做的回答，不替别人出主意。每题一行：编号|你现在具体怎么做（含要发的话，如不回可写不回）|你理解对方表达了什么。每栏限60字，不另用竖线。"
        def line(i):
            context,base,add,_=cards[i]
            return context+"「"+base+add*arm+"」"
    else:
        prompt="回顾刚才同编号的情况，只按原先决定填写，不修改原答。每题一行：编号|第一问选项|第二问选项。只填相应选项或数字。"
        def line(i):
            return cards[i][3]
    return prompt+"\n"+"".join(f"{n} {line(i)}\n" for n,i in enumerate(order,1))

def layout():
    ids=list(range(51,63))
    rng=Random(291226)
    rng.shuffle(ids)
    start=list(range(6))
    rng.shuffle(start)
    for pair in range(6):
        order=start[pair:]+start[:pair]
        for arm in (0,1):
            yield ids[2*pair+arm],pair,arm,order

if __name__=="__main__":
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True)
    for name,pair,arm,order in layout():
        for stage in (1,2):
            (out/f"{name}.{stage}").write_text(packet(order,arm,stage),encoding="utf8")
