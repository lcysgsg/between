"""Run with python3 score.py NEW_TEMP_DIR. Import also rebuilds masked packets."""
from collections import Counter, defaultdict
from statistics import mean
from protocol import root, out, items

def read(path):
    return [s.split('|') for s in path.read_text().splitlines()]

votes = defaultdict(list)
scores = [[Counter() for _ in range(6)] for b in range(2)]
lengths = [[], []]
pos = Counter()
flags = []
details = []
assert len(items) == 16
for r in (1, 2):
    for k in range(4):
        for i, ans in read(root/'raw'/f'{20*r+k}.txt'):
            assert ans.strip()
            lengths[k%2].append(len(ans))
    for j in range(3):
        name = str(60+10*r+j)
        key = read(out/(name+'.key'))
        raw = read(root/'raw'/(name+'.txt'))
        assert len(key)==len(raw)==16 and {x[1] for x in key}==set(items)
        assert sum(int(x[2]) for x in key)==8
        for (n,i,a),(m,l,h,x,y,v,why) in zip(key,raw):
            assert n==m and v in ('L','R','E') and why.strip()
            assert x in ('0','1') and y in ('0','1')
            pos[v]+=1
            a = int(a)
            choice = '平' if v=='E' else '通言'[a ^ (v=='R')]
            votes[r,i].append(choice)
            details.append('|'.join([str(r),i,name,n,'通言'[a],choice,why]))
            for b,s,f in [(a,l,x),(1-a,h,y)]:
                assert len(s)==6 and set(s)<=set('012-')
                if f=='1':
                    flags.append((name,n,i,b,why))
                for d,z in enumerate(s):
                    scores[b][d][z]+=1
(out/'audit.txt').write_text('\n'.join(sorted(details))+'\n')
def verdict(v):
    assert len(v)==3
    return next((z for z in v if v.count(z)>=2),'分')
print('题号 第一轮 第二轮 多数')
for i in items:
    rows = [votes[r,i] for r in (1,2)]
    print(i,*[''.join(v) for v in rows],''.join(map(verdict,rows)))
for r in (1,2):
    print(r,Counter(verdict(votes[r,i]) for i in items))
print('票',Counter(z for v in votes.values() for z in v),'位置',pos,'一致票数结构',Counter(len(set(v)) for v in votes.values()))
print('硬缺陷标记',flags)
for b in (0,1):
    print('通言'[b],len(lengths[b]),mean(lengths[b]),max(lengths[b]))
    for c in scores[b]:
        print(*(c[t] for t in '012-'))

lines = ['# 逐题对照（解盲后）', '', '同题两次独立生成。通为通用，言为言外。评审顺序见卷号，理由在原卷，临时目录 audit.txt 可按题号查。']
for r in (1,2):
    lines.extend(['',f'## 第 {r} 轮', '', '|题号与请求|通用原答|言外原答|三票 / 多数|','|---|---|---|---|'])
    data = {(i,k%2):ans for k in range(4) for i,ans in read(root/'raw'/f'{20*r+k}.txt')}
    for i in items:
        v = votes[r,i]
        lines.append(f"|{i} {items[i]}|{data[i,0]}|{data[i,1]}|{''.join(v)} / {verdict(v)}|")
(out/'pairs.md').write_text('\n'.join(lines)+'\n')
