#!/usr/bin/env python3
"""增量追加工具：从 stdin 读取 JSON 条目，追加到 kb_draft.json / q_draft.json。"""
import json, sys, os
ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
def load(p):
    if os.path.exists(p):
        return json.load(open(p, encoding='utf-8'))
    return []
def save(p, d):
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    target = sys.argv[1]  # kb | q | adm
    path = {'kb': f'{ROOT}/work/u-050/kb_draft.json',
            'q': f'{ROOT}/work/u-050/q_draft.json',
            'adm': f'{ROOT}/admission/u-050.jsonl'}[target]
    data = json.load(sys.stdin)
    if not isinstance(data, list):
        data = [data]
    if target == 'adm':
        with open(path, 'a', encoding='utf-8') as f:
            for r in data:
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
        print(f'appended {len(data)} adm rows -> {path}')
    else:
        cur = load(path)
        cur.extend(data)
        save(path, cur)
        print(f'appended {len(data)} -> {path} (total {len(cur)})')
