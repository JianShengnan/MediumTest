#!/usr/bin/env python3
"""增量落盘助手：把 stdin 的 JSON 对象追加到指定 JSON 数组文件。

用法: echo '{"kid":...}' | .venv/bin/python work/u-030/append.py work/u-030/kb_draft.json
      （stdin 可为单个对象、对象数组，或每行一个对象）
"""
import json, os, sys

path = sys.argv[1]
raw = sys.stdin.read().strip()
items = []
if raw.startswith('['):
    items = json.loads(raw)
else:
    for line in raw.splitlines():
        line = line.strip()
        if line:
            items.append(json.loads(line))

data = []
if os.path.exists(path):
    txt = open(path, encoding='utf-8').read().strip()
    if txt:
        data = json.loads(txt)
data.extend(items)
os.makedirs(os.path.dirname(path), exist_ok=True)
with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
print(f'{path}: +{len(items)} -> {len(data)}')
