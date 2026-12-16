#!/usr/bin/env python3
"""把 batches/bNN.json 增量合并进 kb_draft.json / q_draft.json，并追加 admission。
用法: merge.py b01  -> 读取 work/u-048/batches/b01.json，字段 admission/kb/questions 三个数组。
"""
import json, os, sys

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)
W = 'work/u-048'
tag = sys.argv[1]
src = os.path.join(W, 'batches', tag + '.json')
data = json.load(open(src, encoding='utf-8'))


def append_jsonl(path, rows):
    with open(path, 'a', encoding='utf-8') as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')


def append_array(path, rows):
    cur = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else []
    cur.extend(rows)
    json.dump(cur, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


append_jsonl('admission/u-048.jsonl', data.get('admission', []))
append_array(os.path.join(W, 'kb_draft.json'), data.get('kb', []))
append_array(os.path.join(W, 'q_draft.json'), data.get('questions', []))
print(f'{tag}: admission +{len(data.get("admission", []))}, kb +{len(data.get("kb", []))}, q +{len(data.get("questions", []))}')
