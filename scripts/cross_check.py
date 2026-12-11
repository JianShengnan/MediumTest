#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""交叉抽检比对：同一单元、不同复核人的结果 JSON 比对。

判定分类（逐条目）：
  agree_pass        双方均 pass
  agree_fail        双方均 fail            → 该条目需重新抽取
  mismatch_hard     一方 pass 一方 fail     → 硬分歧，需第三方复核
  mismatch_soft     一方 uncertain 另一方明确 → 软分歧，需第三方复核
  agree_uncertain   双方均 uncertain        → 需第三方复核

不相同率 = verdict 不一致的条目数 / 双方共同判定的条目数。
阈值：>10% 判 CROSS-FAILED，整单元列入「需重新抽取」清单。
"""
import json, os, glob, argparse

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
MISMATCH_THRESHOLD = 0.10


def compare(r1, r2):
    """比对两份结果，返回结构化报告。r1/r2 为结果 dict。"""
    if r1['unit_id'] != r2['unit_id']:
        raise ValueError(f"单元不一致: {r1['unit_id']} vs {r2['unit_id']}")
    v1, v2 = r1['verdicts'], r2['verdicts']
    common = sorted(set(v1) & set(v2))
    items, counts = [], {'agree_pass': 0, 'agree_fail': 0,
                         'mismatch_hard': 0, 'mismatch_soft': 0, 'agree_uncertain': 0}
    only1 = sorted(set(v1) - set(v2))
    only2 = sorted(set(v2) - set(v1))
    for iid in common:
        a, b = v1[iid]['verdict'], v2[iid]['verdict']
        if a == b:
            cls = {'pass': 'agree_pass', 'fail': 'agree_fail', 'uncertain': 'agree_uncertain'}[a]
        elif {a, b} == {'pass', 'fail'}:
            cls = 'mismatch_hard'
        else:
            cls = 'mismatch_soft'
        counts[cls] += 1
        items.append({'item_id': iid, 'r1': a, 'r2': b, 'class': cls,
                      'comment_r1': v1[iid].get('comment', ''), 'comment_r2': v2[iid].get('comment', '')})
    n = len(common)
    mismatch = counts['mismatch_hard'] + counts['mismatch_soft']
    rate = mismatch / n if n else 0.0
    needs_reextract_items = [i['item_id'] for i in items if i['class'] == 'agree_fail']
    third_party_items = [i['item_id'] for i in items
                         if i['class'] in ('mismatch_hard', 'mismatch_soft', 'agree_uncertain')]
    if rate > MISMATCH_THRESHOLD:
        verdict = 'cross-failed'          # 整单元需重新抽取
    elif needs_reextract_items or mismatch or counts['agree_uncertain']:
        verdict = 'third-party-or-reextract'
    else:
        verdict = 'cross-passed'
    return {
        'unit_id': r1['unit_id'], 'spec_version': 'spotcheck-v1.0',
        'reviewers': [r1['reviewer'], r2['reviewer']],
        'result_files': [r1.get('file'), r2.get('file')],
        'common_items': n, 'only_in_r1': only1, 'only_in_r2': only2,
        'counts': counts,
        'mismatch_rate': round(rate, 4),
        'mismatch_threshold': MISMATCH_THRESHOLD,
        'verdict': verdict,
        'reextract_items': needs_reextract_items,
        'third_party_items': sorted(set(third_party_items)),
        'items': items,
    }


def find_results(unit_id, results_dir=None):
    rd = results_dir or f'{ROOT}/spotcheck/results'
    files = sorted(glob.glob(f'{rd}/{unit_id}-*-r*.json'))
    return files


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--unit', required=True)
    ap.add_argument('--results-dir', default=None)
    args = ap.parse_args()
    files = find_results(args.unit, args.results_dir)
    if len(files) < 2:
        raise SystemExit(f'{args.unit} 仅 {len(files)} 份结果，交叉抽检需 ≥2 份（复核人不同的结果文件）')
    results = []
    for f in files[:3]:  # 当前支持两两比对，取前 3 份逐一配对
        d = json.load(open(f, encoding='utf-8'))
        d['file'] = os.path.basename(f)
        results.append(d)
    pairs = [(results[i], results[j]) for i in range(len(results)) for j in range(i + 1, len(results))]
    reports = [compare(a, b) for a, b in pairs]
    merged = {
        'unit_id': args.unit, 'spec_version': 'spotcheck-v1.0',
        'pairs': reports,
        'verdict': max((r['verdict'] for r in reports),
                       key=lambda v: {'cross-failed': 0, 'third-party-or-reextract': 1, 'cross-passed': 2}[v]),
    }
    os.makedirs(f'{ROOT}/spotcheck/cross', exist_ok=True)
    out_json = f'{ROOT}/spotcheck/cross/{args.unit}.json'
    json.dump(merged, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # MD 报告
    L = [f'# {args.unit} 交叉抽检报告\n']
    for r in reports:
        L.append(f"\n## {r['reviewers'][0]} × {r['reviewers'][1]}\n")
        L.append(f"- 共同判定条目：{r['common_items']}（仅一方判定：R1 {len(r['only_in_r1'])} / R2 {len(r['only_in_r2'])}）")
        L.append(f"- 不相同率：**{r['mismatch_rate']*100:.1f}%**（阈值 {MISMATCH_THRESHOLD*100:.0f}%）")
        L.append(f"- 分类：一致通过 {r['counts']['agree_pass']} · 一致不通过 {r['counts']['agree_fail']} · 硬分歧 {r['counts']['mismatch_hard']} · 软分歧 {r['counts']['mismatch_soft']} · 双存疑 {r['counts']['agree_uncertain']}")
        L.append(f"- 结论：**{r['verdict']}**")
        if r['reextract_items']:
            L.append(f"- 需重新抽取条目：{', '.join(r['reextract_items'])}")
        if r['third_party_items']:
            L.append(f"- 需第三方复核条目：{', '.join(r['third_party_items'])}")
        bad = [i for i in r['items'] if i['class'] != 'agree_pass']
        if bad:
            L.append('\n| 条目 | R1 | R2 | 分类 | 备注 |\n| --- | --- | --- | --- | --- |')
            for i in bad:
                L.append(f"| {i['item_id']} | {i['r1']} | {i['r2']} | {i['class']} | {i['comment_r1'] or i['comment_r2'] or '—'} |")
    open(f'{ROOT}/spotcheck/cross/{args.unit}.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(f"交叉报告: spotcheck/cross/{args.unit}.json / .md")
    for r in reports:
        print(f"  {r['reviewers']} 共同 {r['common_items']} 不相同率 {r['mismatch_rate']*100:.1f}% -> {r['verdict']}")


if __name__ == '__main__':
    main()
