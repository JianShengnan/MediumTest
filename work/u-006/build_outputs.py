#!/usr/bin/env python3
"""u-006（初级/14-数字货币及数字人民币概要介绍，63页）产出构建脚本。
内容来源：对 work/u-006/grids/grid01..16.jpg 的逐页视觉判定（2×2 网格，含页码水印）。
运行：python3 work/u-006/build_outputs.py
产出：admission/u-006.jsonl（由增量判定记录整理）、knowledge/初级/u-006.md、
      questions/初级/u-006.jsonl、work/u-006/notes.md
"""
import json, os, re

ROOT = '/Users/jianshengnan/Downloads/中级认证考试知识点'
os.chdir(ROOT)

UNIT = 'u-006'
LEVEL = '初级'
COURSE = '数字货币及数字人民币概要介绍'
PDF = 'pdfs/初级/14-数字货币及数字人民币概要介绍.pdf'
EXTOR = 'DeepSeek-V4.1-Flash(VLM)'
PV = 'extract-v1.0'
GATE = 'admission-gate-v1.0'
SPEC = 'data-contract-v1.0'
MODEL = 'DeepSeek-V4.1-Flash(VLM)'

# 每课题目上限 50（上限非配额下限）：保留高区分度题目，单知识点最多 2 题
TWO_Q = {'kb-u-006-001', 'kb-u-006-002', 'kb-u-006-003', 'kb-u-006-005',
         'kb-u-006-007', 'kb-u-006-010', 'kb-u-006-011', 'kb-u-006-013',
         'kb-u-006-014', 'kb-u-006-017', 'kb-u-006-021', 'kb-u-006-024',
         'kb-u-006-026', 'kb-u-006-027', 'kb-u-006-029'}


def load_json(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


PAGES = [json.loads(l) for l in open(f'admission/{UNIT}.jsonl', encoding='utf-8')]
KBS = load_json(f'work/{UNIT}/kb_draft.json')
QRAW = load_json(f'work/{UNIT}/q_draft.json')

# ---------- 题目筛选：单知识点 ≤2 题、总数 ≤50 ----------
QUESTIONS, seen = [], {}
for q in QRAW:
    n = seen.get(q['kid'], 0)
    limit = 2 if q['kid'] in TWO_Q else 1
    if n >= limit:
        continue
    seen[q['kid']] = n + 1
    QUESTIONS.append(q)
assert len(QUESTIONS) <= 50, len(QUESTIONS)


def build():
    # 1) admission（由逐页增量判定记录整理为最终文件，按页码排序）
    adm = sorted(PAGES, key=lambda r: r['page'])
    lines = []
    for r in adm:
        row = {'unit_id': UNIT, 'page': r['page'], 'page_class': r['page_class'],
               'disposition': r['disposition'], 'reason': r['reason'],
               'model': MODEL, 'gate_version': GATE}
        if r['disposition'] == 'reject':
            row['reject_reason'] = r['reject_reason']
        lines.append(json.dumps(row, ensure_ascii=False))
    os.makedirs('admission', exist_ok=True)
    with open(f'admission/{UNIT}.jsonl', 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

    # 2) knowledge md
    out = ['---', f'- unit_id: {UNIT}', f'- level: {LEVEL}', f'- course: {COURSE}',
           f'- source_pdf: {PDF}', '- source_pages: [1, 63]', f'- extractor: {EXTOR}',
           f'- prompt_version: {PV}', f'- gate_version: {GATE}', f'- spec_version: {SPEC}',
           '---', '', f'# {COURSE} · 知识点', '']
    for kb in KBS:
        out.append(f"## {kb['kid']} {kb['title']}")
        out.append('')
        out.append(f"- unit_id: {UNIT}")
        out.append(f"- level: {LEVEL}")
        out.append(f"- course: {COURSE}")
        out.append(f"- source_pdf: {PDF}")
        out.append(f"- source_pages: {kb['pages']}")
        out.append(f"- disposition: {kb['disp']}")
        out.append(f"- examability: {kb['examability']}")
        out.append(f"- page_class: {kb['pcls']}")
        out.append(f"- extractor: {EXTOR}")
        out.append(f"- prompt_version: {PV}")
        out.append(f"- gate_version: {GATE}")
        out.append(f"- evidence: {kb['evidence']}")
        out.append('- verified: false')
        out.append('')
        out.append(f"**要点**：{kb['points']}")
        out.append('')
        if kb['chart']:
            out.append('**图表转述**：')
            out.append('')
            out.append(kb['chart'])
            out.append('')
        out.append(f"**易错点**：{kb['traps']}")
        out.append('')
    kb_path = f'knowledge/{LEVEL}/{UNIT}.md'
    os.makedirs(os.path.dirname(kb_path), exist_ok=True)
    with open(kb_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out).rstrip() + '\n')

    # 3) questions jsonl（单选的正确项位置轮转，避免答案集中在 A）
    q_lines, single_i = [], 0
    for i, q in enumerate(QUESTIONS, 1):
        qid = f'q-{UNIT}-{i:03d}'
        opts, ans = q['options'], q['answer']
        if q['qtype'] == 'single':
            k = single_i % 4
            single_i += 1
            if k:
                contents = [re.sub(r'^[A-D]\.\s*', '', o) for o in opts]
                n = len(contents)
                orig = ord(ans) - 65
                opts = [f"{chr(65 + j)}. {contents[(j + k) % n]}" for j in range(n)]
                ans = chr(65 + (orig - k) % n)
        row = {'id': qid, 'type': q['qtype'], 'course_id': UNIT, 'stem': q['stem'],
               'options': opts, 'answer': ans, 'explanation': q['explanation'],
               'difficulty': q['difficulty'], 'bloom': q['bloom'], 'origin': 'generated',
               'source_kb_id': q['kid'], 'source_ref': {'pdf': PDF, 'pages': q['pages']},
               'verified': False, 'version': 1}
        q_lines.append(json.dumps(row, ensure_ascii=False))
    q_path = f'questions/{LEVEL}/{UNIT}.jsonl'
    os.makedirs(os.path.dirname(q_path), exist_ok=True)
    with open(q_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(q_lines) + '\n')

    # 4) notes
    disp_cnt, qtype_cnt = {}, {}
    for r in adm:
        disp_cnt[r['disposition']] = disp_cnt.get(r['disposition'], 0) + 1
    for q in QUESTIONS:
        qtype_cnt[q['qtype']] = qtype_cnt.get(q['qtype'], 0) + 1
    kb_obj = sum(1 for k in KBS if k['disp'] == 'keep' and k['examability'] == 'objective')
    kb_bg = sum(1 for k in KBS if k['disp'] == 'background')
    notes = [f'# {UNIT} {LEVEL}/14-数字货币及数字人民币概要介绍（63 页）判定笔记', '',
             '来源：`work/u-006/grids/grid01..16.jpg` 逐页视觉判定（2×2 网格，左上角 P<n> 页码水印），按批次增量落盘。', '',
             '| 页 | page_class | 处置 | 说明 |', '| --- | --- | --- | --- |']
    for r in adm:
        extra = f"（{r.get('reject_reason')}）" if r['disposition'] == 'reject' else ''
        notes.append(f"| {r['page']} | {r['page_class']} | {r['disposition']} | {r['reason']}{extra} |")
    notes.append('')
    notes.append(f"页判定统计：共 {len(adm)} 页；keep {disp_cnt.get('keep', 0)}、background {disp_cnt.get('background', 0)}、"
                 f"reject {disp_cnt.get('reject', 0)}、review {disp_cnt.get('review', 0)}。")
    notes.append('')
    notes.append(f'知识点 {len(KBS)} 条：kb-u-006-001 至 kb-u-006-{len(KBS):03d}；其中 keep+objective {kb_obj} 条、background {kb_bg} 条。')
    notes.append('')
    notes.append(f"题目 {len(QUESTIONS)} 道：single {qtype_cnt.get('single', 0)}、multi {qtype_cnt.get('multi', 0)}、"
                 f"judge {qtype_cnt.get('judge', 0)}；全部关联 keep+objective 知识点，单知识点最多 2 题（≤50 上限）。")
    notes.append('')
    notes.append('判定说明：')
    notes.append('- 封面/目录/章节过渡/结束页（p1/2/10/26/31/39/43/57/63）按 COVER_TOC 拒绝，目录仅作章节定位。')
    notes.append('- 纯界面截图页（p44 线上支付、p45 线下支付）按 UI_SCREENSHOT 拒绝；柜面缴税分步操作页（p46）按 OPERATION_STEPS 拒绝；批量代发柜台/线上分步流程页（p49）按 OPERATION_STEPS 拒绝。')
    notes.append('- 数字货币发展时间线与各国监管法案（p3/4/5/9）、具体项目代币经济（p23 BNB）、单笔跨境/预付案例（p52-56）、系统架构图（p40-42）、个人应用产品说明（p47/48）按 background 保留，不出客观题（时效性强或属技术/案例细节）。')
    notes.append('- 理论部分（稳定币分类与挑战、DLT/密码学/共识与激励、PoW/PoS、销币与EIP-1559、智能合约与Gas、数字人民币原理/运营体系/钱包与隐私/入表计息/核心价值/智能合约底座/发展规划）按 keep + objective 抽取。')
    notes.append('- 所有 keep/background 页均被知识点 source_pages 覆盖；reject 页未出现在任何知识点的 source_pages 中；无 review 页。')
    with open(f'work/{UNIT}/notes.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(notes) + '\n')

    print(f'admission: {len(adm)} 行；知识点: {len(KBS)} 条；题目: {len(QUESTIONS)} 道；notes 已生成。')


if __name__ == '__main__':
    build()
