#!/usr/bin/env python3
"""A01: 建立 manifest.jsonl —— 全部 PDF 的范围冻结清单。

角色判定规则（唯一事实源）：
  duplicate_skip : 路径含 /重复/；以及 D32 的 70 页副本（30-业务需求编写与实务.pdf 才是抽取对象）
  golden_set     : 文件名含 练习题（文字版，走文本通道）
  extract        : 其余顶层课件
unit_id: extract 按「等级目录序 + 文件名」排序编 u-001..u-064；golden 编 g-01..g-07。
"""
import glob, hashlib, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
LEVEL_ORDER = {'初级': 0, '中级': 1, '高级': 2}
D32_SKIP = 'pdfs/初级/29-初级-选修-业务需求编写与实务20250611.pdf'

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

def page_count(path):
    import pdfplumber, logging
    logging.disable(logging.CRITICAL)
    with pdfplumber.open(path) as pdf:
        return len(pdf.pages)

rows = []
for f in sorted(glob.glob('pdfs/**/*.pdf', recursive=True)):
    level = f.split('/')[1]
    name = os.path.basename(f)
    role = None
    if '/重复/' in f:
        role = 'duplicate_skip'
    elif '练习题' in name:
        role = 'golden_set'
    elif f == D32_SKIP:
        role = 'duplicate_skip'
    else:
        role = 'extract'
    rows.append({
        'path': f,
        'level': level if level in LEVEL_ORDER else f.split('/')[1],
        'role': role,
        'sha256': sha256(f),
        'pages': page_count(f),
        'bytes': os.path.getsize(f),
    })

extracts = [r for r in rows if r['role'] == 'extract']
goldens = [r for r in rows if r['role'] == 'golden_set']
skips = [r for r in rows if r['role'] == 'duplicate_skip']

extracts.sort(key=lambda r: (LEVEL_ORDER.get(r['level'], 9), r['path']))
goldens.sort(key=lambda r: (LEVEL_ORDER.get(r['level'], 9), r['path']))
for i, r in enumerate(extracts, 1):
    r['unit_id'] = 'u-%03d' % i
for i, r in enumerate(goldens, 1):
    r['unit_id'] = 'g-%02d' % i

# 副本归属：优先 sha256 精确匹配（字节级相同），其次文件名匹配；仍未命中则标记待追溯
sha_index = {}
for r in extracts:
    sha_index.setdefault(r['sha256'], r['unit_id'])
name_index = {}
for r in extracts:
    name_index.setdefault(os.path.basename(r['path']), r['unit_id'])
unresolved = []
for r in skips:
    r['skip_of'] = sha_index.get(r['sha256']) or name_index.get(os.path.basename(r['path']))
    if r['path'] == D32_SKIP:
        # 聚类结论：与 u-028（76 页代表）页集合重合度 0.914，判为同组副本
        r['skip_of'] = next(e['unit_id'] for e in extracts if '30-业务需求编写与实务' in e['path'])
        r['link_status'] = 'cluster-match'
    if not r['skip_of']:
        r['link_status'] = 'unresolved'
        unresolved.append(r['path'])

# 范围断言（失败即中止，不产出半成品）
assert len(rows) == 106, f'PDF 总数应为 106，实际 {len(rows)}'
assert len(extracts) == 64, f'extract 应为 64，实际 {len(extracts)}'
assert len(goldens) == 7, f'golden_set 应为 7，实际 {len(goldens)}'
assert len(skips) == 35, f'duplicate_skip 应为 35，实际 {len(skips)}'
assert sum(r['pages'] for r in extracts) == 4856, \
    f'抽取权重应为 4856 页，实际 {sum(r["pages"] for r in extracts)}'
ids = [r['unit_id'] for r in extracts + goldens]
assert len(ids) == len(set(ids)), 'unit_id 存在重复'
d32_rep = next(r for r in extracts if '30-业务需求编写与实务' in r['path'])
assert d32_rep['unit_id'] in [r.get('skip_of') for r in skips if r['path'] == D32_SKIP], 'D32 副本未关联到抽取对象'

with open('manifest.jsonl', 'w', encoding='utf-8') as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + '\n')

print(f'manifest.jsonl 写入完成：共 {len(rows)} 行')
print(f'  extract={len(extracts)} (u-001..u-{len(extracts):03d}, {sum(r["pages"] for r in extracts)} 页)')
print(f'  golden_set={len(goldens)} ({sum(r["pages"] for r in goldens)} 页)')
print(f'  duplicate_skip={len(skips)}（文件保留，不派任务）')
print(f'  D32 抽取对象 = {d32_rep["unit_id"]} {d32_rep["path"]}')
linked = sum(1 for r in skips if r.get('skip_of'))
print(f'  副本归属：sha256/文件名关联 {linked}/{len(skips)}，未命中 {len(unresolved)}（标记 link_status=unresolved，不派任务不受影响）')
for p in unresolved[:8]:
    print('   ', p)
