#!/usr/bin/env python3
"""A07: 全量页清单 + 分层抽样（开发标注集 / 独立验收集）。

先建 admission/page_inventory.jsonl（每课件每页：页图字节、md5），
再按 体积桶×等级 分层抽样：约 300 页 = 开发集 240 + 独立验收集 60，
覆盖全部 64 个课件（每课件至少 2 页进入开发集；验收集与开发集课件可重叠但页不重叠）。
"""
import json, os, glob, hashlib, logging, random, collections
logging.disable(logging.CRITICAL)
import pdfplumber

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
random.seed(42)

def bucket(size):
    if size < 40 * 1024:
        return 'S<40KB'
    if size < 80 * 1024:
        return 'M40-80KB'
    return 'L>=80KB'

inv_path = 'admission/page_inventory.jsonl'
units = [json.loads(l) for l in open('manifest.jsonl', encoding='utf-8') if json.loads(l)['role'] == 'extract']
if os.path.exists(inv_path):
    inv = [json.loads(l) for l in open(inv_path, encoding='utf-8')]
else:
    inv = []
    for u in units:
        with pdfplumber.open(u['path']) as pdf:
            for i, p in enumerate(pdf.pages, 1):
                if not p.images:
                    inv.append({'unit_id': u['unit_id'], 'level': u['level'], 'page': i, 'img_bytes': 0, 'img_md5': None})
                    continue
                d = p.images[0]['stream'].get_data()
                inv.append({'unit_id': u['unit_id'], 'level': u['level'], 'page': i,
                            'img_bytes': len(d), 'img_md5': hashlib.md5(d).hexdigest()})
        print(u['unit_id'], 'done', flush=True)
    os.makedirs('admission', exist_ok=True)
    with open(inv_path, 'w', encoding='utf-8') as f:
        for r in inv:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')

print('页清单:', len(inv), '页；分布:', dict(collections.Counter(bucket(r['img_bytes']) for r in inv)))
uniq_md5 = len({r['img_md5'] for r in inv if r['img_md5']})
print('唯一页图 md5:', uniq_md5)

# 分层抽样：层级 = 等级 × 体积桶
strata = collections.defaultdict(list)
for r in inv:
    strata[(r['level'], bucket(r['img_bytes']))].append(r)

DEV_TARGET, VAL_TARGET = 240, 60
dev, val = [], []
# 每个课件至少 2 页进开发集（保证覆盖），再按层比例补足
by_unit = collections.defaultdict(list)
for r in inv:
    by_unit[r['unit_id']].append(r)
picked = set()
for uid, rows in by_unit.items():
    for r in random.sample(rows, min(2, len(rows))):
        dev.append(r); picked.add((r['unit_id'], r['page']))
remain_dev = DEV_TARGET - len(dev)
keys = list(strata)
total = sum(len(v) for k, v in strata.items() if (v[0]['unit_id'], v[0]['page']) not in picked)
alloc = {k: max(1, round(remain_dev * len([r for r in v if (r['unit_id'], r['page']) not in picked]) / total)) for k, v in strata.items()}
for k in keys:
    cand = [r for r in strata[k] if (r['unit_id'], r['page']) not in picked]
    take = random.sample(cand, min(alloc[k], len(cand)))
    for r in take:
        dev.append(r); picked.add((r['unit_id'], r['page']))
# 验收集：同样分层，但排除已选页
val_cand = [r for r in inv if (r['unit_id'], r['page']) not in picked]
vstrata = collections.defaultdict(list)
for r in val_cand:
    vstrata[(r['level'], bucket(r['img_bytes']))].append(r)
vtotal = sum(len(v) for v in vstrata.values())
for k, v in vstrata.items():
    take = random.sample(v, min(max(1, round(VAL_TARGET * len(v) / vtotal)), len(v)))
    val.extend(take)

os.makedirs('admission/sampling', exist_ok=True)
with open('admission/sampling/development-set.jsonl', 'w', encoding='utf-8') as f:
    for r in sorted(dev, key=lambda x: (x['unit_id'], x['page'])):
        r2 = {**r, 'bucket': bucket(r['img_bytes']), 'set': 'dev', 'label': None, 'labeled_by': None}
        f.write(json.dumps(r2, ensure_ascii=False) + '\n')
with open('admission/sampling/validation-set.jsonl', 'w', encoding='utf-8') as f:
    for r in sorted(val, key=lambda x: (x['unit_id'], x['page'])):
        r2 = {**r, 'bucket': bucket(r['img_bytes']), 'set': 'val', 'label': None, 'labeled_by': None}
        f.write(json.dumps(r2, ensure_ascii=False) + '\n')

d_units = len({r['unit_id'] for r in dev}); v_units = len({r['unit_id'] for r in val})
print(f'\n开发集 {len(dev)} 页，覆盖 {d_units}/64 课件；独立验收集 {len(val)} 页，覆盖 {v_units} 课件')
print('开发集分层:', dict(collections.Counter((r['level'], bucket(r['img_bytes'])) for r in dev)))
print('验收集分层:', dict(collections.Counter((r['level'], bucket(r['img_bytes'])) for r in val)))
overlap = {(r['unit_id'], r['page']) for r in dev} & {(r['unit_id'], r['page']) for r in val}
print('开发/验证页重叠:', len(overlap))
