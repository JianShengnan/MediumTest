#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成仓库抽检进度状态：spotcheck/status.json + spotcheck/进度总览.md

单元状态机：
  pending-extract      未抽取（无知识点文件）
  extracted            已抽取，未抽样
  sampled              已抽样，无抽检结果
  spotcheck-passed     抽检全部通过（judge 条目 0 fail 0 uncertain 且判定完整）
  spotcheck-uncertain  抽检通过但存在存疑条目
  spotcheck-failed     抽检存在不通过条目 → 需重新抽取
  cross-passed         交叉抽检不相同率 ≤ 阈值且无分歧/不通过
  third-party-or-reextract / cross-failed → 需重新抽取或第三方复核
"""
import json, os, glob, collections, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
RE = [json.loads(l) for l in open(f'{ROOT}/manifest.jsonl', encoding='utf-8')]
extracts = [r for r in RE if r['role'] == 'extract']
LEVEL = {'初级': 0, '中级': 1, '高级': 2}

units = []
for r in sorted(extracts, key=lambda x: x['unit_id']):
    uid = r['unit_id']
    kb_file = glob.glob(f'{ROOT}/knowledge/*/{uid}.md')
    sample_file = f'{ROOT}/spotcheck/samples/{uid}.json'
    results = sorted(glob.glob(f'{ROOT}/spotcheck/results/{uid}-*-r*.json'))
    cross_file = f'{ROOT}/spotcheck/cross/{uid}.json'
    st, detail = 'pending-extract', {}
    if kb_file:
        st = 'extracted'
    if kb_file and os.path.exists(sample_file):
        st = 'sampled'
    if results:
        parsed = []
        for f in results:
            d = json.load(open(f, encoding='utf-8'))
            s = d.get('summary', {})
            parsed.append({'reviewer': d.get('reviewer'), 'round': d.get('round', 1),
                           'file': os.path.basename(f),
                           'judged': s.get('items_judged', 0), 'total': s.get('items_total', 0),
                           'pass': s.get('pass', 0), 'fail': s.get('fail', 0),
                           'uncertain': s.get('uncertain', 0),
                           'exported_at': d.get('exported_at')})
        detail['spotcheck'] = parsed
        fails = sum(p['fail'] for p in parsed)
        uncs = sum(p['uncertain'] for p in parsed)
        complete = all(p['judged'] == p['total'] and p['total'] > 0 for p in parsed)
        if fails:
            st = 'spotcheck-failed'
        elif uncs:
            st = 'spotcheck-uncertain'
        elif complete:
            st = 'spotcheck-passed'
        else:
            st = 'spotcheck-partial'
    if os.path.exists(cross_file) and st not in ('pending-extract', 'extracted', 'sampled'):
        c = json.load(open(cross_file, encoding='utf-8'))
        st = c['verdict']
        detail['cross'] = [{'reviewers': p['reviewers'], 'mismatch_rate': p['mismatch_rate'],
                            'verdict': p['verdict']} for p in c['pairs']]
    units.append({'unit_id': uid, 'level': r['level'], 'path': r['path'],
                  'pages': r['pages'], 'status': st, **detail})

c = collections.Counter(u['status'] for u in units)
status = {
    'spec_version': 'spotcheck-v1.0', 'generated_at': datetime.datetime.now().isoformat(timespec='seconds'),
    'summary': {k: c.get(k, 0) for k in ['pending-extract', 'extracted', 'sampled',
                'spotcheck-partial', 'spotcheck-passed', 'spotcheck-uncertain',
                'spotcheck-failed', 'third-party-or-reextract', 'cross-passed', 'cross-failed']},
    'needs_reextract': [u['unit_id'] for u in units if u['status'] in ('spotcheck-failed', 'cross-failed')],
    'needs_third_party': [u['unit_id'] for u in units if u['status'] == 'third-party-or-reextract'],
    'units': units,
}
json.dump(status, open(f'{ROOT}/spotcheck/status.json', 'w', encoding='utf-8'),
          ensure_ascii=False, indent=1)

# 进度总览 MD
L = [f'# 抽检进度总览（生成于 {status["generated_at"]}）\n']
L.append('| 状态 | 单元数 |\n| --- | --- |')
ZN = {'pending-extract': '未抽取', 'extracted': '已抽取未抽样', 'sampled': '已抽样待抽检',
      'spotcheck-partial': '抽检进行中', 'spotcheck-passed': '抽检通过',
      'spotcheck-uncertain': '抽检通过（含存疑）', 'spotcheck-failed': '抽检不通过',
      'third-party-or-reextract': '需第三方/重抽', 'cross-passed': '交叉抽检通过',
      'cross-failed': '交叉抽检不通过'}
for k, z in ZN.items():
    if c.get(k):
        L.append(f'| {z}（{k}） | {c[k]} |')
L.append(f'\n## 需重新抽取清单\n')
L.append('\n'.join(f'- {u}' for u in status['needs_reextract']) or '（无）')
L.append(f'\n## 需第三方复核清单\n')
L.append('\n'.join(f'- {u}' for u in status['needs_third_party']) or '（无）')
L.append('\n## 单元明细\n')
L.append('| unit_id | 等级 | 页数 | 状态 | 抽检结果 | 交叉结果 |\n| --- | --- | --- | --- | --- | --- |')
for u in units:
    sp = '；'.join(f"{p['reviewer']}r{p['round']}: {p['pass']}✓/{p['fail']}✗/{p['uncertain']}? （{p['judged']}/{p['total']}）"
                  for p in u.get('spotcheck', [])) or '—'
    cx = '；'.join(f"{'×'.join(p['reviewers'])}: {p['mismatch_rate']*100:.0f}% {p['verdict']}"
                  for p in u.get('cross', [])) or '—'
    L.append(f"| {u['unit_id']} | {u['level']} | {u['pages']} | {ZN.get(u['status'], u['status'])} | {sp} | {cx} |")
open(f'{ROOT}/spotcheck/进度总览.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print(f"status.json: {len(units)} 单元  状态分布 {dict(c)}")
print(f"需重新抽取: {status['needs_reextract'] or '无'}  需第三方: {status['needs_third_party'] or '无'}")
