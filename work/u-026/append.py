#!/usr/bin/env python3
"""增量落盘助手：把一批判定/知识点/题目追加到 work/u-026 的草稿文件。"""
import json, os, sys
ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
W = os.path.join(ROOT, 'work/u-026')
MODEL = 'DeepSeek-V4.1-Flash(VLM)'
GATE = 'admission-gate-v1.0'

def _load(p):
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as f:
        t = f.read().strip()
    return json.loads(t) if t else []

def _save(p, obj):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)

def main():
    batch = json.load(sys.stdin)
    adm = os.path.join(ROOT, 'admission/u-026.jsonl')
    os.makedirs(os.path.dirname(adm), exist_ok=True)
    with open(adm, 'a', encoding='utf-8') as f:
        for p in batch.get('pages', []):
            row = {'unit_id': 'u-026', 'page': p['page'], 'page_class': p['cls'],
                   'disposition': p['disp'], 'reason': p['reason'],
                   'model': MODEL, 'gate_version': GATE}
            if p['disp'] == 'reject':
                row['reject_reason'] = p.get('rej')
            f.write(json.dumps(row, ensure_ascii=False) + '\n')
    kbp = os.path.join(W, 'kb_draft.json')
    kbs = _load(kbp); kbs.extend(batch.get('kbs', [])); _save(kbp, kbs)
    qp = os.path.join(W, 'q_draft.json')
    qs = _load(qp); qs.extend(batch.get('qs', [])); _save(qp, qs)
    print(f"pages+{len(batch.get('pages',[]))} kbs+{len(batch.get('kbs',[]))} qs+{len(batch.get('qs',[]))}")

if __name__ == '__main__':
    main()
