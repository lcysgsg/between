"""Export eight public synthetic examples for independent human coding practice.
Never reads or saves human responses. Use an empty destination outside the repo.
"""
import csv
import json
import sys
from pathlib import Path
from random import Random
from deal import cards, layout
from transfer import msgs

root = Path(__file__).resolve().parent
first = json.loads((root/"first.json").read_text(encoding="utf8"))
extra = json.loads((root/"extra.json").read_text(encoding="utf8"))
sources = [(54,0),(61,1),(62,2),(51,3),(55,4),(60,5)]
rows = []
for sid,i in sources:
    _,_,arm,order = next(x for x in layout() if x[0]==sid)
    context,base,add,_ = cards[i]
    n=order.index(i)
    _,action,understanding=first[str(sid)].splitlines()[n].split('|')
    rows.append((f"{sid}.{n+1}",context,base+add*arm,action,understanding))
for sid,k in [(81,"短隐"),(71,"旧言")]:
    action,understanding,_=extra[str(sid)].strip().split('|')
    rows.append((str(sid),cards[2][0],msgs[k],action,understanding))

if __name__=="__main__":
    dest=Path(sys.argv[1]).resolve()
    if dest.is_relative_to(root.parents[1]):
        raise SystemExit("选仓库外的新目录，保护后续人审记录")
    dest.mkdir(exist_ok=False)
    header=["卷内编号","已经做或打算做什么","认为对方说了什么","尚未确定什么","原答证据片段","若有疑义写另一种读法"]
    key=[]
    for name,seed in [("J",301),("K",302)]:
        folder=dest/name
        folder.mkdir()
        order=rows.copy()
        Random(seed).shuffle(order)
        book=["# 独立编码练习","材料均为合成场景和 AI 模拟首答。只记录回答中有依据的内容，允许未知。无需给表达打分，勿推断人格。填同目录空表，单独交回。"]
        with (folder/"blank.csv").open("w",encoding="utf-8-sig",newline="") as f:
            writer=csv.writer(f)
            writer.writerow(header)
            for j,(ref,context,message,action,understanding) in enumerate(order,1):
                code=f"{name}{j}"
                book.extend([f"## {code}",context+"「"+message+"」","接收者打算做的事　"+action,"接收者的理解　"+understanding])
                writer.writerow([code]+[""]*5)
                key.append((code,ref))
        (folder/"book.md").write_text("\n\n".join(book)+"\n",encoding="utf8")
    with (dest/"host-only.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.writer(f)
        writer.writerow(["卷内编号","来源卷.位置或单题号"])
        writer.writerows(key)
