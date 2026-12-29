"""Development coverage, no chat excerpts."""
from pathlib import Path
from collections import Counter, defaultdict
import json
root=Path(__file__).resolve().parents[1]
rows=[json.loads(line) for f in sorted((root/'cases').glob('*.jsonl')) for line in f.read_text().splitlines() if line and json.loads(line)['split']=='dev']
groups=defaultdict(list)
print('# M1 开发覆盖 · 按记录统计\n')
print('共',len(rows),'条。仅按首标签和关系显示，不把同组变体当成独立样本。\n')
for field in ['relationship','source','status']:
    print('-',field, '，'.join(f'{k} {v}' for k,v in Counter(r[field] for r in rows).items()))
print('- 有草稿',sum(bool(r['draft']) for r in rows),'，多条消息',sum(len(r['messages'])>1 for r in rows))
print('\n|编号|首标签|关系|消息数|原稿|对照|\n|---|---|---|---|---|---|')
for r in sorted(rows,key=lambda x:x['id']):
    g=r['contrast_group']
    if g:
        groups[g].append(r['id'])
    print(f"|{r['id']}|{r['tags'][0]}|{r['relationship']}|{len(r['messages'])}|{'有' if r['draft'] else '无'}|{g or '—'}|")
print('\n## 对照组',len(groups),'组\n')
for g,ids in groups.items():
    assert len(ids)>1
    print('-',g,'、'.join(ids))
