#!/usr/bin/env python3
"""增量落盘助手：python3 work/u-007/append.py batchNN.json
batchNN.json = {"admission":[...], "kb":[...], "q":[...]}  任一键可省略"""
import json, os, sys
ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)
b = json.load(open(sys.argv[1], encoding='utf-8'))
if b.get('admission'):
    with open('admission/u-007.jsonl', 'a', encoding='utf-8') as f:
        for r in b['admission']:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
for key, path in (('kb', 'work/u-007/kb_draft.json'), ('q', 'work/u-007/q_draft.json')):
    if b.get(key):
        cur = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else []
        cur += b[key]
        json.dump(cur, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', {k: len(b.get(k) or []) for k in ('admission', 'kb', 'q')})
