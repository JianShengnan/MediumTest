#!/usr/bin/env python3
"""A08: 结构校验器。校验知识点 MD 与题目 JSONL 是否符合 data-contract。

用法：
  python3 scripts/validate.py --unit u-028        # 校验单个单元
  python3 scripts/validate.py --golden            # 校验 golden_raw
  python3 scripts/validate.py --all               # 校验全部已产出单元

退出码 0 = 全绿；1 = 存在违规（逐条列出）。
"""
import json, re, os, sys, glob, argparse, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

DISPOSITION = {'keep', 'background', 'reject', 'review'}
EXAMABILITY = {'objective', 'background', 'none'}
QTYPE = {'single', 'multi', 'judge'}
BLOOM = {'remember', 'understand', 'apply', 'analyze'}
PAGE_CLASS = {'cover', 'toc', 'transition', 'concept_definition', 'principle_policy',
              'taxonomy_framework', 'mechanism_process', 'comparison', 'fact_metric',
              'ui_screenshot', 'step_by_step_operation', 'config_or_command',
              'example_dump', 'mixed', 'other'}
KB_ID = re.compile(r'^kb-(u-\d{3})-(\d{3})$')
Q_ID = re.compile(r'^q-(u-\d{3})-(\d{3})$')

def load_manifest():
    rows = [json.loads(l) for l in open('manifest.jsonl', encoding='utf-8')]
    return {r['unit_id']: r for r in rows if r.get('unit_id')}

def parse_kb_file(path):
    """解析一个知识点 MD，返回 (条目列表, 错误列表)。"""
    errors, entries = [], []
    text = open(path, encoding='utf-8').read()
    blocks = re.split(r'^## (kb-u-\d{3}-\d{3})\s*', text, flags=re.M)
    if len(blocks) < 3:
        errors.append(f'{path}: 未找到任何知识点条目标题（## kb-u-...）')
        return entries, errors
    for i in range(1, len(blocks) - 1, 2):
        kid, body = blocks[i], blocks[i + 1]
        meta = {}
        for m in re.finditer(r'^- (\w+):\s*(.+)$', body, flags=re.M):
            meta[m.group(1)] = m.group(2).strip()
        e = {'id': kid, 'meta': meta, 'path': path}
        entries.append(e)
        if not KB_ID.match(kid):
            errors.append(f'{path}: 编号格式非法 {kid}')
        unit_expect = KB_ID.match(kid).group(1) if KB_ID.match(kid) else None
        if meta.get('unit_id') != unit_expect:
            errors.append(f'{kid}: unit_id({meta.get("unit_id")}) 与编号前缀({unit_expect})不一致')
        if meta.get('disposition') not in DISPOSITION:
            errors.append(f'{kid}: disposition 非法 {meta.get("disposition")!r}')
        if meta.get('examability') not in EXAMABILITY:
            errors.append(f'{kid}: examability 非法 {meta.get("examability")!r}')
        if meta.get('page_class') not in PAGE_CLASS:
            errors.append(f'{kid}: page_class 非法 {meta.get("page_class")!r}')
        sp = meta.get('source_pages')
        if not sp or not re.match(r'^\[[\d,\s]+\]$', sp):
            errors.append(f'{kid}: source_pages 缺失或格式非法 {sp!r}')
        for req in ('source_pdf', 'level', 'course', 'evidence', 'extractor', 'prompt_version'):
            if not meta.get(req):
                errors.append(f'{kid}: 缺必填字段 {req}')
        if meta.get('verified') not in ('true', 'false'):
            errors.append(f'{kid}: verified 必须为 true/false，实际 {meta.get("verified")!r}')
    return entries, errors

def validate_unit(unit_id, mf):
    errors = []
    u = mf.get(unit_id)
    if not u:
        return [f'manifest 中不存在 {unit_id}']
    # 知识点
    kb_path = f'knowledge/{u["level"]}/{unit_id}.md'
    kb_entries = []
    if os.path.exists(kb_path):
        kb_entries, errs = parse_kb_file(kb_path)
        errors += errs
        # 页码范围校验
        for e in kb_entries:
            sp = e['meta'].get('source_pages', '')
            pages = [int(x) for x in re.findall(r'\d+', sp)]
            if pages and (min(pages) < 1 or max(pages) > u['pages']):
                errors.append(f'{e["id"]}: source_pages 超出 PDF 实际页数({u["pages"]})')
    # admission 记录
    adm_path = f'admission/{unit_id}.jsonl'
    if os.path.exists(adm_path):
        for i, line in enumerate(open(adm_path, encoding='utf-8'), 1):
            r = json.loads(line)
            if r.get('disposition') not in DISPOSITION:
                errors.append(f'{adm_path}:{i}: disposition 非法')
            if r.get('disposition') == 'reject' and not r.get('reject_reason'):
                errors.append(f'{adm_path}:{i}: reject 缺 reject_reason')
            if 1 <= r.get('page', 0) <= u['pages'] is False:
                errors.append(f'{adm_path}:{i}: 页码越界')
            if r.get('disposition') == 'reject' and r.get('page') in [int(x) for e in kb_entries for x in re.findall(r'\d+', e['meta'].get('source_pages', ''))]:
                errors.append(f'{adm_path}:{i}: reject 页 {r["page"]} 产出了知识点')
    # 题目
    q_path = f'questions/{u["level"]}/{unit_id}.jsonl'
    kb_ids = {e['id'] for e in kb_entries}
    n_q = 0
    if os.path.exists(q_path):
        for i, line in enumerate(open(q_path, encoding='utf-8'), 1):
            n_q += 1
            q = json.loads(line)
            if q.get('type') not in QTYPE:
                errors.append(f'{q_path}:{i}: type 非法 {q.get("type")!r}')
            if not Q_ID.match(q.get('id', '')):
                errors.append(f'{q_path}:{i}: 题目编号格式非法 {q.get("id")!r}')
            elif Q_ID.match(q['id']).group(1) != unit_id:
                errors.append(f'{q_path}:{i}: 题目编号前缀与单元不符')
            if q.get('source_kb_id') not in kb_ids:
                errors.append(f'{q_path}:{i}: source_kb_id {q.get("source_kb_id")!r} 不在本单元知识点中')
            opts = q.get('options') or []
            if q.get('type') == 'single' and len(opts) < 4:
                errors.append(f'{q_path}:{i}: 单选选项不足 4 个')
            if q.get('type') == 'multi' and len(opts) < 4:
                errors.append(f'{q_path}:{i}: 多选选项不足 4 个')
            if q.get('type') == 'judge' and len(opts) != 2:
                errors.append(f'{q_path}:{i}: 判断题选项必须为 2 个')
            if q.get('bloom') not in BLOOM:
                errors.append(f'{q_path}:{i}: bloom 非法')
            sr = q.get('source_ref') or {}
            pg = sr.get('pages') or []
            if pg and (min(pg) < 1 or max(pg) > u['pages']):
                errors.append(f'{q_path}:{i}: source_ref 页码越界')
            if q.get('verified') not in (True, False):
                errors.append(f'{q_path}:{i}: verified 必须为布尔值')
            if q.get('origin') not in ('generated', 'source'):
                errors.append(f'{q_path}:{i}: origin 非法')
        if n_q > 50:
            errors.append(f'{q_path}: 题数 {n_q} 超过每课上限 50')
        # 联动：出题的知识点必须 keep + objective
        obj_ids = {e['id'] for e in kb_entries
                   if e['meta'].get('disposition') == 'keep' and e['meta'].get('examability') == 'objective'}
        for i, line in enumerate(open(q_path, encoding='utf-8'), 1):
            q = json.loads(line)
            if q.get('source_kb_id') not in obj_ids:
                errors.append(f'{q_path}:{i}: 题目关联知识点不满足 keep+objective')
    else:
        if kb_entries and any(e['meta'].get('examability') == 'objective' for e in kb_entries):
            errors.append(f'{unit_id}: 存在 objective 知识点但缺 questions 文件')
    return errors

def validate_golden():
    errors = []
    path = 'questions/golden/golden_raw.jsonl'
    if not os.path.exists(path):
        return ['golden_raw.jsonl 不存在']
    ids, n = set(), 0
    for i, line in enumerate(open(path, encoding='utf-8'), 1):
        n += 1
        q = json.loads(line)
        if not q.get('golden_id'):
            errors.append(f'{path}:{i}: 缺 golden_id')
        elif q['golden_id'] in ids:
            errors.append(f'{path}:{i}: golden_id 重复 {q["golden_id"]}')
        ids.add(q.get('golden_id'))
        if q.get('type') not in QTYPE:
            errors.append(f'{path}:{i}: type 非法')
        if q.get('answer') is None:
            errors.append(f'{path}:{i}: 缺答案')
        if q.get('type') == 'multi' and q.get('answer'):
            bad = [c for c in q['answer'] if c not in q.get('options', {})]
            if bad:
                errors.append(f'{path}:{i}: 多选答案含非法选项 {bad}')
    print(f'golden_raw: {n} 题，其中带 duplicate_of {sum(1 for l in open(path, encoding="utf-8") if json.loads(l).get("duplicate_of"))} 题（不入正式库）')
    return errors

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--unit'); ap.add_argument('--golden', action='store_true'); ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    mf = load_manifest()
    errors = []
    if a.golden:
        errors += validate_golden()
    units = [a.unit] if a.unit else ([r for r in mf if r.startswith('u-')] if a.all else [])
    for uid in units:
        errors += validate_unit(uid, mf)
    if errors:
        print(f'校验未通过，共 {len(errors)} 项：')
        for e in errors:
            print(' -', e)
        sys.exit(1)
    print('校验通过' + (f'（{len(units)} 个单元）' if units else ''))

if __name__ == '__main__':
    main()
