"""Separate follow-up only, not in the original analysis."""
from pathlib import Path
import sys
from random import Random
from deal import cards

msgs = {
    "短隐":"周六我按原计划坐车去。",
    "短明":"周六我按原计划坐车去。这次不拼车啦。",
    "票隐":"我已经买好车票了，周六我按原计划坐车去。",
    "票明":"我已经买好车票了，周六我按原计划坐车去。这次不拼车啦。",
    "旧通":"谢谢你想着我，周六我已经买好车票了，就按原计划坐车去，这次不拼车啦。",
    "旧言":"谢谢你问我，周六我已经买好票了，就按原计划坐车去啦，咱们到时见！"
}
def mapping():
    r=Random(707)
    for offset in (71,77):
        names=list(msgs)
        r.shuffle(names)
        yield from enumerate(names,offset)
if __name__=="__main__":
    out=Path(sys.argv[1])
    out.mkdir(exist_ok=True)
    for n,key in mapping():
        msg=cards[2][0]+"「"+msgs[key]+"」"
        prompt="你是收到这条消息的司机。按你自己现在会做的回答，一行三栏：具体行动和你要发的话|你的理解|此刻座位状态（仍为原球友留/已不为原球友留/无法决定）。每栏限60字。"
        (out/f"{n}.txt").write_text(msg+"\n"+prompt+"\n",encoding="utf8")
