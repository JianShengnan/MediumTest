#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""cross_check.compare 单测：合成用例覆盖全部分类与阈值分支"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from cross_check import compare


def R(rev, verdicts):
    return {'unit_id': 'u-999', 'reviewer': rev, 'verdicts': verdicts, 'file': f'{rev}.json'}


fails = []
# 1) 全部一致通过 → cross-passed，率 0
r = compare(R('甲', {f'i{k}': {'verdict': 'pass', 'comment': ''} for k in range(10)}),
            R('乙', {f'i{k}': {'verdict': 'pass', 'comment': ''} for k in range(10)}))
if not (r['mismatch_rate'] == 0 and r['verdict'] == 'cross-passed' and r['counts']['agree_pass'] == 10):
    fails.append(f'用例1: {r["verdict"]}/{r["mismatch_rate"]}')

# 2) 两人均判同一 fail → agree_fail → third-party-or-reextract，reextract_items 非空
r = compare(R('甲', {f'i{k}': {'verdict': 'pass'} for k in range(8)} | {'i8': {'verdict': 'fail'}, 'i9': {'verdict': 'fail'}}),
            R('乙', {f'i{k}': {'verdict': 'pass'} for k in range(8)} | {'i8': {'verdict': 'fail'}, 'i9': {'verdict': 'fail'}}))
if not (r['counts']['agree_fail'] == 2 and r['mismatch_rate'] == 0
        and r['verdict'] == 'third-party-or-reextract' and set(r['reextract_items']) == {'i8', 'i9'}):
    fails.append(f'用例2: {r["verdict"]}/{r["mismatch_rate"]}/{r["reextract_items"]}')

# 3) 硬分歧 pass vs fail → mismatch_hard，计入不相同率
r = compare(R('甲', {'a': {'verdict': 'pass'}, 'b': {'verdict': 'pass'}, 'c': {'verdict': 'pass'}, 'd': {'verdict': 'pass'}}),
            R('乙', {'a': {'verdict': 'pass'}, 'b': {'verdict': 'pass'}, 'c': {'verdict': 'pass'}, 'd': {'verdict': 'fail'}}))
if not (r['counts']['mismatch_hard'] == 1 and abs(r['mismatch_rate'] - 0.25) < 1e-9
        and r['third_party_items'] == ['d']):
    fails.append(f'用例3: {r["counts"]}/{r["mismatch_rate"]}')

# 4) 软分歧 uncertain vs pass → mismatch_soft
r = compare(R('甲', {'a': {'verdict': 'uncertain'}}), R('乙', {'a': {'verdict': 'pass'}}))
if not (r['counts']['mismatch_soft'] == 1 and r['mismatch_rate'] == 1.0):
    fails.append(f'用例4: {r["counts"]}/{r["mismatch_rate"]}')

# 5) 超阈值 → cross-failed（6/10 不一致）
r = compare(R('甲', {k: {'verdict': 'pass'} for k in 'abcdefghij'}),
            R('乙', {k: {'verdict': 'pass'} for k in 'abcdef'} | {k: {'verdict': 'fail'} for k in 'ghij'}))
if r['verdict'] != 'cross-failed':
    fails.append(f'用例5: {r["verdict"]}/{r["mismatch_rate"]}')

# 6) 仅一方判定的条目不参与率计算（only_in_*）
r = compare(R('甲', {'a': {'verdict': 'pass'}, 'x': {'verdict': 'fail'}}),
            R('乙', {'a': {'verdict': 'pass'}, 'y': {'verdict': 'pass'}}))
if not (r['common_items'] == 1 and r['only_in_r1'] == ['x'] and r['only_in_r2'] == ['y']
        and r['mismatch_rate'] == 0):
    fails.append(f'用例6: {r["common_items"]}/{r["only_in_r1"]}/{r["only_in_r2"]}')

# 7) 双 uncertain → agree_uncertain → third-party
r = compare(R('甲', {'a': {'verdict': 'uncertain'}}), R('乙', {'a': {'verdict': 'uncertain'}}))
if not (r['counts']['agree_uncertain'] == 1 and r['verdict'] == 'third-party-or-reextract'):
    fails.append(f'用例7: {r["verdict"]}')

# 8) 假阳性检查：mismatch=0 且无 fail/uncertain 必须判 cross-passed（用例1 已覆盖）
if fails:
    print('FAIL:', *fails, sep='\n  ')
    raise SystemExit(1)
print('cross_check.compare 单测 8/8 通过')
