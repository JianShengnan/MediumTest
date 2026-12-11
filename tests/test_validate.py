#!/usr/bin/env python3
"""A08 单测：validate.py 合规样例通过 + 各类违规样例被拦截。"""
import os, json, shutil, tempfile, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'scripts'))
import validate as V  # import 时会 chdir 到仓库根

def make_sandbox():
    tmp = tempfile.mkdtemp()
    os.chdir(tmp)
    # 假 PDF：u-001，30 页
    os.makedirs('knowledge/初级', exist_ok=True)
    os.makedirs('questions/初级', exist_ok=True)
    os.makedirs('admission', exist_ok=True)
    open('manifest.jsonl', 'w', encoding='utf-8').write(json.dumps({
        'path': 'pdfs/初级/x.pdf', 'level': '初级', 'role': 'extract',
        'sha256': 'x', 'pages': 30, 'bytes': 1, 'unit_id': 'u-001'}, ensure_ascii=False) + '\n')
    return tmp

def write_kb(entries_md):
    open('knowledge/初级/u-001.md', 'w', encoding='utf-8').write(entries_md)

def write_questions(lines):
    open('questions/初级/u-001.jsonl', 'w', encoding='utf-8').write('\n'.join(lines))

GOOD_KB = """## kb-u-001-001 同步复制三模式

- unit_id: u-001
- level: 初级
- course: 测试课程
- source_pdf: pdfs/初级/x.pdf
- source_pages: [5, 6]
- page_class: comparison
- disposition: keep
- examability: objective
- evidence: 原文第5页对比表
- extractor: tester
- prompt_version: admission-gate-v0.9
- verified: false
- revision: 1

### 定义
测试定义。
"""

GOOD_Q = [json.dumps({
    'id': 'q-u-001-001', 'type': 'single', 'course_id': 'u-001',
    'stem': '题干', 'options': ['A.甲', 'B.乙', 'C.丙', 'D.丁'], 'answer': 'B',
    'explanation': '解析', 'difficulty': 2, 'bloom': 'apply', 'origin': 'generated',
    'source_kb_id': 'kb-u-001-001',
    'source_ref': {'pdf': 'pdfs/初级/x.pdf', 'pages': [5]},
    'verified': False, 'version': 1}, ensure_ascii=False)]

def expect_errors(name, should_contain, errors):
    hit = any(should_contain in e for e in errors)
    print(('  PASS ' if hit else '  FAIL ') + name)
    return hit

results = []

# 1) 合规样例 → 0 错误
make_sandbox()
write_kb(GOOD_KB)
write_questions(GOOD_Q)
mf = V.load_manifest()
errs = V.validate_unit('u-001', mf)
results.append(('合规样例 0 错误', errs == [], f'实际: {errs}'))
print('合规样例:', 'PASS' if errs == [] else f'FAIL {errs}')

# 2) 枚举非法
make_sandbox()
write_kb(GOOD_KB.replace('disposition: keep', 'disposition: banned'))
write_questions(GOOD_Q)
errs = V.validate_unit('u-001', V.load_manifest())
results.append(('disposition 非法被拦截', expect_errors('d', 'disposition 非法', errs), errs))

# 3) 页码越界
make_sandbox()
write_kb(GOOD_KB.replace('source_pages: [5, 6]', 'source_pages: [29, 99]'))
write_questions(GOOD_Q)
errs = V.validate_unit('u-001', V.load_manifest())
results.append(('source_pages 越界被拦截', expect_errors('p', '超出 PDF 实际页数', errs), errs))

# 4) 题目 type 非法 + source_kb_id 不存在
make_sandbox()
write_kb(GOOD_KB)
write_questions([json.dumps({**json.loads(GOOD_Q[0]), 'type': 'fill', 'source_kb_id': 'kb-u-001-999'}, ensure_ascii=False)])
errs = V.validate_unit('u-001', V.load_manifest())
results.append(('type 非法被拦截', expect_errors('t', 'type 非法', errs), errs))
results.append(('source_kb_id 不存在被拦截', expect_errors('k', '不在本单元知识点中', errs), errs))

# 5) background 知识点出题被拦截
make_sandbox()
write_kb(GOOD_KB.replace('examability: objective', 'examability: background'))
write_questions(GOOD_Q)
errs = V.validate_unit('u-001', V.load_manifest())
results.append(('background 出题被拦截', expect_errors('b', '不满足 keep+objective', errs), errs))

# 6) 超配额
make_sandbox()
write_kb(GOOD_KB)
write_questions([json.dumps({**json.loads(GOOD_Q[0]), 'id': f'q-u-001-{i:03d}'}, ensure_ascii=False) for i in range(1, 52)])
errs = V.validate_unit('u-001', V.load_manifest())
results.append(('超 50 题上限被拦截', expect_errors('q', '超过每课上限 50', errs), errs))

# 7) golden 校验：重复 id 与非法答案
make_sandbox()
os.makedirs('questions/golden', exist_ok=True)
g = json.loads(GOOD_Q[0])
rows = [{**g, 'golden_id': 'q-golden-001', 'type': 'judge', 'options': [], 'answer': '正确'},
        {**g, 'golden_id': 'q-golden-001', 'type': 'single', 'answer': None}]
open('questions/golden/golden_raw.jsonl', 'w', encoding='utf-8').write('\n'.join(json.dumps(r, ensure_ascii=False) for r in rows))
errs = V.validate_golden()
results.append(('golden 重复 id 被拦截', expect_errors('g1', 'golden_id 重复', errs), errs))
results.append(('golden 缺答案被拦截', expect_errors('g2', '缺答案', errs), errs))

os.chdir('/')
shutil.rmtree(tmp := None) if False else None

print('\n=== A08 单测汇总 ===')
passed = sum(1 for _, ok, _ in results if ok)
for name, ok, detail in results:
    print(f'  {"PASS" if ok else "FAIL"} {name} {"" if ok else detail}')
print(f'{passed}/{len(results)} 通过')
sys.exit(0 if passed == len(results) else 1)
