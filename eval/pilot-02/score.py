"""python3 score.py > choices.md"""
from collections import Counter
import json
from pathlib import Path
from statistics import median
from deal import layout, cards

root = Path(__file__).resolve().parent
def read(name):
    data = json.loads((root/f"{name}.json").read_text(encoding="utf8"))
    assert sorted(map(int,data))==list(range(51,63))
    result = {}
    for sid,rows in data.items():
        lines = [x.split("|") for x in rows.splitlines()]
        assert [x[0] for x in lines]==list("123456")
        for n,u,v in lines:
            assert u and v
            result[int(sid),int(n)] = u,v
    return result

a,b = read("first"),read("second")
print("# 试验 02 · 原答、追问和同题序配对\n")
print("每行左为当时自由回答，右为后来对两道问题的自述。配对只表示题序相同，两个编号是不同会话。\n")
for i,(context,base,add,queries) in enumerate(cards):
    print(f"## R{i+1}\n\n{context} A「{base}」或 B「{base+add}」\n\n{queries}\n")
    print("|序组|版本|卷号.位置|首答行动|首答理解|追问一|追问二|\n|---|---|---|---|---|---|---|")
    vals = {}
    for sid,pair,arm,order in layout():
        n = order.index(i)+1
        vals[arm,pair] = b[sid,n]
        print(f"|{pair+1}|{'AB'[arm]}|{sid}.{n}|"+'|'.join(a[sid,n]+b[sid,n])+"|")
    for k in (0,1):
        print(f"\n第{k+1}问\n")
        for arm in (0,1):
            answers = [vals[arm,j][k] for j in range(6)]
            assert all(v in queries or (i==1 and k==0 and v in '12345') for v in answers)
            middle = f" 中位数 {median(map(int,answers))}" if i==1 and k==0 else ""
            print("-","AB"[arm],*(f"{x} {c}" for x,c in Counter(answers).items()),*([middle.strip()] if middle else []))
        print("- 同序 A → B",*(f"{x}→{y} {c}" for (x,y),c in Counter((vals[0,j][k],vals[1,j][k]) for j in range(6)).items()))
    print()

from transfer import mapping, msgs
extra=json.loads((root/"extra.json").read_text(encoding="utf8"))
assert sorted(map(int,extra))==list(range(71,83))
print("## 02b · 单题复测\n\n|卷|条件|来信|行动|理解|座位|\n|---|---|---|---|---|---|")
for key,msg in msgs.items():
    for n,k in mapping():
        if k==key:
            line=extra[str(n)].strip()
            assert line.count("|")==2 and line.split("|")[-1] in ("仍为原球友留","已不为原球友留","无法决定")
            print(f"|{n}|{k}|{msg}|{line}|")
