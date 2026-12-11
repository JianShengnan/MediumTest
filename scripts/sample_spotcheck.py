#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""抽检抽样：按 unit 确定性生成抽检样本（两人交叉抽检使用同一份样本）。

样本构成：
  1) 知识点条目：ceil(20% * KB数)，至少 5 条，最多 12 条（确定性伪随机，seed=unit_id）
  2) 题目：被抽中知识点下的全部题目（逐题可判通过/不通过）
  3) 页拦截审计：从 reject/background 页抽样 ceil(10%)，至少 3 页，
     复核「拦截是否正确」——通过=拦截正确，不通过=存在漏抽
"""
import json, os, re, glob, hashlib, random, math, argparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SPEC = 'spotcheck-v1.0'


def parse_knowledge_md(path):
    """解析 knowledge/<level>/<unit>.md 为条目列表（frontmatter + 章节）"""
    text = open(path, encoding='utf-8').read()
    entries = []
    blocks = re.split(r'^## (kb-[uog]-\d{3}-\d{3})\s*', text, flags=re.M)
    # blocks: [前导, id1, 正文1, id2, 正文2 ...]
    for i in range(1, len(blocks) - 1, 2):
        kid, body = blocks[i], blocks[i + 1]
        meta = dict(re.findall(r'^- (\w+):\s*(.+)$', body, flags=re.M))
        pages = [int(x) for x in re.findall(r'\d+', meta.get('source_pages', ''))]
        defn = re.search(r'### 定义\n(.+?)\n', body)
        pts = re.findall(r'^- (.+)$', body.split('### 要点')[1].split('###')[0], flags=re.M) if '### 要点' in body else []
        entries.append({'kb_id': kid, 'title': blocks[i].split(kid)[1].strip() if kid in blocks[i] else kid,
                        'pages': pages, 'definition': (defn.group(1).strip() if defn else ''),
                        'points': pts, 'disposition': meta.get('disposition', 'keep'),
                        'examability': meta.get('examability', 'objective')})
    return entries


def sample_unit(unit_id):
    # 定位知识点文件
    kbs = glob.glob(f'{ROOT}/knowledge/*/{unit_id}.md')
    if not kbs:
        raise SystemExit(f'未找到 {unit_id} 的知识点文件')
    entries = [e for e in parse_knowledge_md(kbs[0]) if e['disposition'] == 'keep']
    meta_pdf = dict(re.findall(r'^- (\w+):\s*(.+)$', open(kbs[0], encoding='utf-8').read(), flags=re.M)).get('source_pdf', '').strip()
    # 题目
    qfile = glob.glob(f'{ROOT}/questions/*/{unit_id}.jsonl')
    questions = []
    if qfile:
        for line in open(qfile[0], encoding='utf-8'):
            questions.append(json.loads(line))
    q_by_kb = {}
    for q in questions:
        q_by_kb.setdefault(q['source_kb_id'], []).append(q['id'])
    # 页拦截审计候选：admission 文件中的 reject/background 页
    adm = f'{ROOT}/admission/{unit_id}.jsonl'
    audit_pages = []
    if os.path.exists(adm):
        for line in open(adm, encoding='utf-8'):
            r = json.loads(line)
            if r['disposition'] in ('reject', 'background'):
                audit_pages.append(r['page'])
    # 确定性抽样
    rng = random.Random(hashlib.sha256(unit_id.encode()).hexdigest())
    n_kb = min(max(math.ceil(len(entries) * 0.2), min(5, len(entries))), 12)
    kb_sample = sorted(rng.sample(entries, n_kb), key=lambda e: e['kb_id'])
    audit_sample = sorted(rng.sample(audit_pages, min(max(math.ceil(len(audit_pages) * 0.1), min(3, len(audit_pages))), 8))) if audit_pages else []
    q_ids = sorted(qid for e in kb_sample for qid in q_by_kb.get(e['kb_id'], []))
    return {
        'unit_id': unit_id, 'spec_version': SPEC,
        'source_pdf': meta_pdf,
        'kb_total': len(entries), 'kb_sample': [e['kb_id'] for e in kb_sample],
        'kb_detail': kb_sample,
        'question_ids': q_ids,
        'audit_pages': audit_sample,
        'audit_pages_total': len(audit_pages),
        'note': '抽样为确定性（seed=unit_id），交叉复核双方使用同一份样本',
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--unit', required=True)
    args = ap.parse_args()
    s = sample_unit(args.unit)
    os.makedirs(f'{ROOT}/spotcheck/samples', exist_ok=True)
    out = f'{ROOT}/spotcheck/samples/{args.unit}.json'
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(s, f, ensure_ascii=False, indent=1)
    print(f"样本: spotcheck/samples/{args.unit}.json")
    print(f"  知识点抽样 {len(s['kb_sample'])}/{s['kb_total']} ({s['kb_sample']})")
    print(f"  题目 {len(s['question_ids'])} 题")
    print(f"  页拦截审计 {len(s['audit_pages'])}/{s['audit_pages_total']} 页 {s['audit_pages']}")


if __name__ == '__main__':
    main()
