"""Offline counts only. Reject unknown fields or unrecognised values without printing raw data."""
import json
import sys
from collections import Counter
from pathlib import Path

choices={
 'version':['0.2'],
 'mode':['理解来话','检查草稿','找个说法'],
 'sample':['自填','朋友倾诉','拼车留座','工作确认','分享好消息','想静一静','补救失约','朋友的隐私','听听语气'],
 'path':['本地','模型','未复查'],
 'value':['不确定','有帮助','没区别','反而更难决定'],
 'choice':['没决定','保留原稿','有修改','不回复','继续确认'],
 'issue':['暂时没有','没理解语境','表达不自然','建议太多','越过边界','没有可用建议','操作不方便']
}

def summarize(paths):
    totals={k:Counter() for k in choices}
    skipped=0
    for f in paths:
        try:
            if f.is_symlink() or f.stat().st_size>2048:
                raise ValueError
            d=json.loads(f.read_text(encoding="utf8"))
            if not isinstance(d,dict) or d.keys()!=choices.keys() or any(d[k] not in v for k,v in choices.items()):
                raise ValueError
        except (OSError,ValueError,RecursionError):
            skipped+=1
            continue
        for k in choices:
            totals[k][d[k]]+=1
    return {'各项计次':totals,'未纳入':skipped}

if __name__=='__main__':
    print(json.dumps(summarize(Path(sys.argv[1]).glob("*.json")),ensure_ascii=False,indent=2))
