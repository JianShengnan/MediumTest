#!/usr/bin/env python3
"""增量落盘助手：adm / kb / q，每次只追加不覆盖。"""
import json, os, sys
ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)
UNIT = 'u-014'; MODEL = 'DeepSeek-V4.1-Flash(VLM)'; GATE = 'admission-gate-v1.0'
ADM = f'admission/{UNIT}.jsonl'; KB = f'work/{UNIT}/kb_draft.json'; QD = f'work/{UNIT}/q_draft.json'
os.makedirs(f'work/{UNIT}', exist_ok=True)


def adm(page, pcls, disp, reason, reject=None):
    r = dict(unit_id=UNIT, page=page, page_class=pcls, disposition=disp, reason=reason,
             model=MODEL, gate_version=GATE)
    if reject:
        r['reject_reason'] = reject
    with open(ADM, 'a', encoding='utf-8') as f:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')


def kb(kid, title, pages, pcls, disp, examability, points, chart, traps, evidence):
    arr = json.load(open(KB, encoding='utf-8')) if os.path.exists(KB) else []
    arr.append(dict(kid=kid, title=title, pages=pages, pcls=pcls, disp=disp,
                    examability=examability, points=points, chart=chart,
                    traps=traps, evidence=evidence))
    json.dump(arr, open(KB, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def q(qid, qtype, stem, options, answer, explanation, kb, pages, difficulty, bloom):
    arr = json.load(open(QD, encoding='utf-8')) if os.path.exists(QD) else []
    arr.append(dict(qid=qid, qtype=qtype, stem=stem, options=options, answer=answer,
                    explanation=explanation, kb=kb, pages=pages,
                    difficulty=difficulty, bloom=bloom))
    json.dump(arr, open(QD, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)


def next_kid():
    arr = json.load(open(KB, encoding='utf-8')) if os.path.exists(KB) else []
    return f'kb-{UNIT}-{len(arr) + 1:03d}'


def next_qid():
    arr = json.load(open(QD, encoding='utf-8')) if os.path.exists(QD) else []
    return f'q-{UNIT}-{len(arr) + 1:03d}'
